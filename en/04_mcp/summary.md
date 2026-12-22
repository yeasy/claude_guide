## Chapter Summary

**MCP gives AI applications one interface to tools and data, so a single server can serve many applications. What a server may and may not do still has to be limited by credentials, by the server itself, and by the host application.**

- **What MCP is (4.1)**: A standard protocol turns M×N integrations into M+N. If you don’t want to write configuration, use Connectors.
- **Architecture and concepts (4.2)**: The host creates one client per server. The model calls tools, the application selects resources, and the user triggers prompts. The current revision has no handshake or sessions, and each request carries its own version and capabilities.
- **Configuration and use (4.3)**: The client starts local servers. Open only the directories and repositories you need, keep credentials out of command arguments, and prefer OAuth.
- **Combining servers (4.4)**: Read-only access comes from accounts, tokens, and server options, not from the prompt. When a task handles outside content, don’t also grant high-risk write permissions.
- **Custom servers (4.5)**: Divide tools by task, validate arguments and permissions inside the server, and on failure return `isError` with a way to fix the call.

Software without an API can’t be connected this way. It has to be operated through its graphical interface, which is the subject of the next chapter.

➡️ [Chapter 5: Computer Use](../05_computer_use/README.md)
