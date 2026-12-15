## Chapter Summary

Tool use lets Claude retrieve information beyond its training data, work with current records, and request actions from external systems.

### Key Concepts Reviewed

#### What Tools Do

Tools **extend the range of problems Claude can solve**.
*   **Client tools**: Developers retain control. Claude identifies intent and generates arguments.
*   **Managed tools**: Anthropic provides ready-to-use capabilities such as web search. Section 3.1 uses “managed” instead of “server-side” to avoid confusion with client tools that developers deploy on their own servers.

#### Tool Definitions

*   **The Description Is a Prompt**: A tool's description forms part of the system prompt and determines how accurately Claude calls the tool.
*   **JSON Schema**: Precise parameter definitions (Enum, Required, Format) are the first line of defense against hallucinated arguments.

#### Request, Compute, Act, and Report Back

The agent's execution cycle has four steps:
1.  **Stop Reason**: Detect the `tool_use` signal.
2.  **Execution**: Run business logic in parallel or sequentially.
3.  **Result**: Construct a `tool_result` containing Text, Image, or Document content.
4.  **History**: Maintain the complete conversation history.

#### Complex Orchestration

*   **Parallel execution**: Use asyncio to reduce latency when calling multiple tools.
*   **Human-in-the-loop (HITL)**: Require human approval before critical operations to ensure safety.
*   **State management**: Distinguish between state that belongs in the context and state that belongs in an external database.

#### Advanced Features

*   **Programmatic tool calling**: Claude writes code instead of generating JSON for each call, making complex logic and large volumes of data much more efficient to process.
*   **Tool Search**: Deferred loading lets agents access thousands of tools while staying within token limits.

### Developer Checklist

Before you start building an agent, review each item:
- [ ] **Naming conventions**: Are my tool names clear and easy to distinguish from existing tools?
- [ ] **Complete descriptions**: Does each description explain when to use the tool, how to format its arguments, and what it returns?
- [ ] **Error handling**: When an API call fails, do I return `is_error: true` with an error message that explains what to do next?
- [ ] **Token budget**: Are my tool definitions too verbose? Do I need Tool Search?
- [ ] **Security**: Have I granted excessive privileges, such as `DROP TABLE`, for convenience? Is there a human confirmation step?

### Next Chapter

Even after you define tools, connecting to different data sources (Google Drive, Slack, PostgreSQL) often requires tedious integration work.

**MCP (Model Context Protocol)** provides a common standard that makes extending Claude's capabilities as straightforward as plugging in a USB device.

➡️ [Continue to Chapter 4: MCP (Model Context Protocol)](../04_mcp/README.md)

---

> 📝 **Found an error or have a suggestion?** Please open an [issue](https://github.com/yeasy/claude_guide/issues) or submit a [PR](https://github.com/yeasy/claude_guide/pulls).
