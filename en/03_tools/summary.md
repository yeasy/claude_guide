## Chapter Summary

**Claude decides which tool to call and with what arguments. Your code makes the process dependable: it validates arguments, returns a result for every call, gets approval for high-risk actions, and limits the loop.**

- **How tools work (3.1)**: Your program runs client tools, and Anthropic runs hosted tools. Definitions, thinking, and accumulated history all use tokens.
- **Schemas (3.2)**: Say in the description when to use a tool and what it returns. Give each tool one purpose, combine steps that usually run together, and keep irreversible steps separate for approval.
- **Handling results (3.3)**: Return one `tool_result` for each `tool_use`, including failures. Keep the response content unchanged, thinking blocks included. Never treat a refusal or truncated output as success.
- **Orchestration (3.4)**: Run dependent calls in sequence and independent ones in parallel. Enforce human approval in code, and apply an approval only to the arguments that were shown.
- **Programmatic calling (3.5)**: Claude calls tools in bulk from code, and intermediate results stay out of the context. It suits fan-out and filtering large results, not sequential work that needs reasoning at every step.
- **Tool search (3.6)**: Deferring definitions saves context and reduces wrong tool choices. Consistent prefixes and clear descriptions determine whether a tool can be found.
- **Structured outputs (3.7)**: `output_config.format` constrains the final response, and `strict: true` constrains tool arguments. Both guarantee only the format, so check `stop_reason` before parsing.

➡️ [Chapter 4: Model Context Protocol (MCP)](../04_mcp/README.md)
