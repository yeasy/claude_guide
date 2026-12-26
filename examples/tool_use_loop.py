"""Complete client-tool loop with replayed assistant calls and matched results."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from inspect import Parameter, signature
from typing import Any, get_type_hints


MODEL = "claude-sonnet-5-6"


@dataclass(frozen=True)
class ToolLoopResult:
    answer: str
    messages: tuple[dict[str, Any], ...]


def _value(value: Any, name: str, default: Any = None) -> Any:
    return value.get(name, default) if isinstance(value, Mapping) else getattr(value, name, default)


def _plain_block(block: Any) -> dict[str, Any]:
    if isinstance(block, Mapping):
        return dict(block)
    model_dump = getattr(block, "model_dump", None)
    if callable(model_dump):
        return dict(model_dump(mode="json", exclude_none=True))
    result = {"type": _value(block, "type")}
    for name in ("id", "name", "input", "text"):
        item = _value(block, name)
        if item is not None:
            result[name] = item
    return result


SCHEMA_TYPES = {str: "string", int: "integer", bool: "boolean"}


def _parameter_types(tool: Callable[..., Any]) -> dict[str, type]:
    hints = get_type_hints(tool)
    types = {}
    for name, parameter in signature(tool).parameters.items():
        if parameter.kind not in {Parameter.POSITIONAL_OR_KEYWORD, Parameter.KEYWORD_ONLY}:
            raise TypeError(f"{name} must accept a keyword argument")
        expected = hints.get(name, str)
        if expected not in SCHEMA_TYPES:
            raise TypeError(f"Unsupported parameter type for {name}: {expected}")
        if parameter.default is not Parameter.empty and type(parameter.default) is not expected:
            raise TypeError(f"Invalid default for {name}")
        types[name] = expected
    return types


def _tool_schema(name: str, tool: Callable[..., Any]) -> dict[str, Any]:
    parameters = signature(tool).parameters
    properties = {key: {"type": SCHEMA_TYPES[t]} for key, t in _parameter_types(tool).items()}
    required = [key for key, param in parameters.items() if param.default is Parameter.empty]
    return {
        "name": name,
        "description": (tool.__doc__ or f"Execute the local {name} tool.").strip(),
        "input_schema": {
            "type": "object",
            "properties": properties,
            "required": required,
            "additionalProperties": False,
        },
    }


def _run_tool(call: Mapping[str, Any], tools: Mapping[str, Callable[..., Any]]) -> dict[str, Any]:
    """Return exactly one tool_result; report failures to Claude instead of raising."""
    result = {"type": "tool_result", "tool_use_id": str(call["id"])}
    name = str(call["name"])
    if name not in tools:
        return {**result, "content": f"Unknown tool: {name}", "is_error": True}
    try:
        tool = tools[name]
        arguments = signature(tool).bind(**call.get("input", {}))
        types = _parameter_types(tool)
        for key, value in arguments.arguments.items():
            if type(value) is not types[key]:  # In Python, bool is a subclass of int.
                raise TypeError(f"{key} must be a {SCHEMA_TYPES[types[key]]}")
        return {**result, "content": str(tool(**arguments.arguments))}
    except Exception as error:  # Redact secrets and internal details here in production.
        return {**result, "content": f"{type(error).__name__}: {error}", "is_error": True}


def run_tool_loop(
    prompt: str,
    *,
    tools: Mapping[str, Callable[..., Any]],
    create: Callable[..., Any] | None = None,
    max_turns: int = 8,
) -> ToolLoopResult:
    if create is None:
        from anthropic import Anthropic

        create = Anthropic().messages.create
    messages: list[dict[str, Any]] = [{"role": "user", "content": prompt}]
    definitions = [_tool_schema(name, tools[name]) for name in sorted(tools)]
    for _ in range(max_turns):
        response = create(
            model=MODEL,
            max_tokens=2048,
            messages=messages,
            tools=definitions,
        )
        stop_reason = _value(response, "stop_reason")
        blocks = [_plain_block(block) for block in _value(response, "content", [])]
        if stop_reason == "refusal":
            raise RuntimeError("Claude refused during the tool loop")
        if stop_reason == "end_turn":
            answer = "".join(block.get("text", "") for block in blocks if block["type"] == "text")
            return ToolLoopResult(answer=answer, messages=tuple(messages))

        if stop_reason != "tool_use":
            raise RuntimeError(f"Incomplete tool loop response: {stop_reason}")
        calls = [block for block in blocks if block["type"] == "tool_use"]
        if not calls:
            raise RuntimeError("tool_use stop reason without a tool_use block")
        messages.append({"role": "assistant", "content": blocks})
        messages.append({"role": "user", "content": [_run_tool(call, tools) for call in calls]})
    raise RuntimeError("tool loop exceeded max_turns")


if __name__ == "__main__":
    print("Import run_tool_loop() and provide explicitly authorized local tools.")
