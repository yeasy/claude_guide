from __future__ import annotations

import asyncio
import importlib.util
import re
import sys
import unittest
from importlib.metadata import version
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

from anthropic.types import (
    Message,
    TextBlock as AnthropicTextBlock,
    ThinkingBlock,
    ToolUseBlock,
    Usage,
)
from claude_agent_sdk import AssistantMessage, ResultMessage, TextBlock as AgentTextBlock


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"


def load(name: str):
    path = EXAMPLES / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise AssertionError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def api_message(*, content, stop_reason: str) -> Message:
    return Message(
        id="msg_test",
        content=content,
        model="claude-sonnet-5-6",
        role="assistant",
        stop_reason=stop_reason,
        stop_sequence=None,
        type="message",
        usage=Usage(input_tokens=1, output_tokens=1),
    )


class GoldenPathTests(unittest.TestCase):
    def test_langgraph_revisions_use_feedback_and_stop(self):
        for edition in ("", "en/"):
            with self.subTest(edition=edition or "zh"):
                self.check_langgraph_revisions(edition)

    def check_langgraph_revisions(self, edition: str):
        chapter = (ROOT / edition / "08_agent/8.5_collaboration.md").read_text(encoding="utf-8")
        section = chapter.split("#### LangGraph\n", 1)[1]
        nodes = section.split("```python\n", 1)[1].split("\n```", 1)[0]
        llm = Mock()
        fake_sdk = SimpleNamespace(ChatAnthropic=Mock(return_value=llm))
        namespace = {}
        with patch.dict(sys.modules, {"langchain_anthropic": fake_sdk}):
            exec(nodes, namespace)

        state = {"task": "sort"}
        reviewer = llm.with_structured_output.return_value
        verdict = namespace["Review"]
        llm.with_structured_output.assert_called_once_with(verdict, method="json_schema")
        reviewer.invoke.return_value = verdict(approved=False, feedback="Not LGTM: handle empty input")
        llm.invoke.return_value.text = "first draft"
        for stop in ("max_tokens", "refusal", "model_context_window_exceeded"):
            llm.invoke.return_value.response_metadata = {"stop_reason": stop}
            with self.assertRaises(RuntimeError):
                namespace["coder_agent"](state)
        llm.invoke.return_value.response_metadata = {"stop_reason": "end_turn"}
        state.update(namespace["coder_agent"](state))
        state.update(namespace["reviewer_agent"](state))
        self.assertEqual(namespace["after_review"](state), "revise")

        state.update(namespace["coder_agent"](state))
        prompt = llm.invoke.call_args.args[0]
        self.assertIn("first draft", prompt)
        self.assertIn("Not LGTM: handle empty input", prompt)
        state.update(namespace["reviewer_agent"](state))
        state.update(namespace["coder_agent"](state))
        state.update(namespace["reviewer_agent"](state))
        self.assertFalse(state["review"].approved)
        self.assertEqual(namespace["after_review"](state), "end")

        reviewer.invoke.return_value = verdict(approved=True, feedback="All cases pass")
        fresh = {"task": "sort"}
        fresh.update(namespace["coder_agent"](fresh))
        fresh.update(namespace["reviewer_agent"](fresh))
        self.assertEqual(namespace["after_review"](fresh), "end")

    def test_messages_request_schema_and_refusal_handling(self):
        module = load("messages_api")
        calls = []
        response = api_message(
            content=[AnthropicTextBlock(type="text", text="你好", citations=None)],
            stop_reason="end_turn",
        )
        self.assertIsInstance(response, Message)

        def fake_create(**request):
            calls.append(request)
            return response

        result = module.send_message("你好", create=fake_create)
        self.assertEqual(result, "你好")
        self.assertEqual(
            calls,
            [
                {
                    "model": "claude-sonnet-5-6",
                    "max_tokens": 4096,
                    "messages": [{"role": "user", "content": "你好"}],
                }
            ],
        )

        refusal = api_message(content=[], stop_reason="refusal")
        self.assertIsInstance(refusal, Message)

        def refused(**_request):
            return refusal

        with self.assertRaises(module.ClaudeRefusalError):
            module.send_message("unsafe", create=refused)

    def test_truncated_messages_and_tool_replies_are_not_answers(self):
        create = Mock(return_value=api_message(content=[], stop_reason="max_tokens"))
        with self.assertRaisesRegex(RuntimeError, "max_tokens"):
            load("messages_api").send_message("hello", create=create)
        with self.assertRaisesRegex(RuntimeError, "max_tokens"):
            load("tool_use_loop").run_tool_loop("hello", tools={}, create=create)

    def test_tool_loop_replays_assistant_call_and_matched_tool_result(self):
        module = load("tool_use_loop")
        calls = []

        response_values = (
            api_message(
                content=[
                    ThinkingBlock(type="thinking", thinking="plan", signature="sig"),
                    ToolUseBlock(
                        type="tool_use",
                        id="toolu_weather_1",
                        name="weather",
                        input={"city": "Paris"},
                        caller=None,
                    ),
                ],
                stop_reason="tool_use",
            ),
            api_message(
                content=[AnthropicTextBlock(type="text", text="Paris: 21 C", citations=None)],
                stop_reason="end_turn",
            ),
        )
        self.assertTrue(all(isinstance(response, Message) for response in response_values))
        responses = iter(response_values)

        def fake_create(**request):
            calls.append(request)
            return next(responses)

        result = module.run_tool_loop(
            "weather?",
            tools={"weather": lambda city: f"{city}: 21 C"},
            create=fake_create,
        )
        self.assertEqual(result.answer, "Paris: 21 C")
        self.assertEqual(len(calls), 2)
        self.assertEqual(calls[0]["tools"][0]["input_schema"]["required"], ["city"])
        self.assertEqual(calls[0]["tools"][0]["input_schema"]["properties"]["city"]["type"], "string")
        replay = calls[1]["messages"]
        self.assertEqual(replay[1]["role"], "assistant")
        self.assertEqual(replay[1]["content"][0], {"type": "thinking", "thinking": "plan", "signature": "sig"})
        self.assertEqual(replay[1]["content"][1]["id"], "toolu_weather_1")
        self.assertEqual(replay[2]["role"], "user")
        self.assertEqual(replay[2]["content"][0]["type"], "tool_result")
        self.assertEqual(replay[2]["content"][0]["tool_use_id"], "toolu_weather_1")
        self.assertEqual(replay[2]["content"][0]["content"], "Paris: 21 C")

    def test_tool_parameter_types_are_enforced_before_execution(self):
        module = load("tool_use_loop")
        calls = []

        def subtotal(nights: int, breakfast: bool = False):
            calls.append((nights, breakfast))
            return nights * (120 if breakfast else 100)

        schema = module._tool_schema("subtotal", subtotal)["input_schema"]
        self.assertEqual(schema["properties"], {"nights": {"type": "integer"}, "breakfast": {"type": "boolean"}})
        self.assertEqual(schema["required"], ["nights"])

        def run(**inputs):
            call = {"id": "a", "name": "subtotal", "input": inputs}
            return module._run_tool(call, {"subtotal": subtotal})

        for inputs in ({"nights": "2"}, {"nights": True}, {"nights": 2, "breakfast": 1}, {}):
            self.assertTrue(run(**inputs)["is_error"])
        self.assertEqual(run(nights=2)["content"], "200")
        self.assertEqual(run(nights=2, breakfast=True)["content"], "240")
        self.assertEqual(calls, [(2, False), (2, True)])

        def complex_input(data: list):
            pass

        with self.assertRaises(TypeError):
            module._tool_schema("complex", complex_input)

    def test_tool_failures_are_reported_to_claude(self):
        calls = [
            ToolUseBlock(type="tool_use", id=f"toolu_{i}", name=name, input={"city": "Paris"}, caller=None)
            for i, name in enumerate(("weather", "broken", "missing"))
        ]
        replies = iter([
            api_message(content=calls, stop_reason="tool_use"),
            api_message(content=[AnthropicTextBlock(type="text", text="ok", citations=None)], stop_reason="end_turn"),
        ])

        def broken(city):
            raise TimeoutError(city)

        result = load("tool_use_loop").run_tool_loop(
            "weather?",
            tools={"weather": lambda city: "21 C", "broken": broken},
            create=lambda **_: next(replies),
        )
        results = result.messages[-1]["content"]
        self.assertEqual([item["tool_use_id"] for item in results], ["toolu_0", "toolu_1", "toolu_2"])
        self.assertEqual([item.get("is_error", False) for item in results], [False, True, True])

    def test_agent_sdk_success_and_error_events_without_network(self):
        module = load("agent_sdk_minimal")
        success_events = (
            AssistantMessage(content=[AgentTextBlock(text="working")], model="claude-sonnet-5-6"),
            ResultMessage(
                subtype="success",
                duration_ms=1,
                duration_api_ms=1,
                is_error=False,
                num_turns=1,
                session_id="session_test",
                result="done",
            ),
        )
        self.assertIsInstance(success_events[0], AssistantMessage)
        self.assertIsInstance(success_events[1], ResultMessage)

        async def successful_events(_prompt):
            for event in success_events:
                yield event

        result = asyncio.run(module.run_agent("task", event_source=successful_events))
        self.assertEqual(result.result, "done")
        self.assertEqual(result.assistant_messages, ("working",))

        failure = ResultMessage(
            subtype="error_during_execution",
            duration_ms=1,
            duration_api_ms=1,
            is_error=True,
            num_turns=1,
            session_id="session_test",
            result=None,
            errors=["tool failed"],
        )
        self.assertIsInstance(failure, ResultMessage)

        async def failing_events(_prompt):
            yield failure

        with self.assertRaisesRegex(module.AgentRunError, "tool failed"):
            asyncio.run(module.run_agent("task", event_source=failing_events))

    def test_dependencies_are_exact_and_chapters_link_all_examples(self):
        requirements = (EXAMPLES / "requirements.txt").read_text(encoding="utf-8").splitlines()
        expected_packages = ("anthropic", "claude-agent-sdk")
        self.assertEqual(len(requirements), len(expected_packages))
        for package, requirement in zip(expected_packages, requirements):
            with self.subTest(package=package):
                name, separator, pinned = requirement.partition("==")
                self.assertEqual((name, separator), (package, "=="))
                self.assertIsNotNone(
                    re.fullmatch(r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)", pinned),
                    "requirements must pin an exact stable version",
                )
                if package == "claude-agent-sdk":
                    self.assertGreaterEqual(
                        tuple(map(int, pinned.split("."))),
                        (0, 2, 121),
                        "claude-agent-sdk must include the fix for GHSA-h4mw-j7qp-8mwm",
                    )
                self.assertEqual(version(package), pinned, "installed version must match requirements.txt")
        routes = {
            "12_appendix/12.1_api_ref.md": ("messages_api.py",),
            "03_tools/3.3_results.md": ("tool_use_loop.py",),
            "08_agent/8.6_agent_sdk_deep_dive.md": ("agent_sdk_minimal.py",),
            "README.md": ("messages_api.py", "tool_use_loop.py", "agent_sdk_minimal.py"),
        }
        for relative, markers in routes.items():
            text = (ROOT / relative).read_text(encoding="utf-8")
            for marker in markers:
                self.assertIn(marker, text, relative)
        self.assertIn("python3 -m unittest", (ROOT / "README.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
