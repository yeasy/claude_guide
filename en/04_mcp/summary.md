## Chapter Summary

The Model Context Protocol (MCP) lets AI applications reuse data integrations across hosts.

### Key Concepts

#### What the Protocol Offers

*   **Standardization**: Clients and servers communicate using the common JSON-RPC 2.0 protocol.
*   **Decoupling**. Application developers use a common protocol. Tool developers handle the underlying data source once and expose it to compatible clients.
*   **The USB-C analogy**: Connecting to a data source is as simple as plugging in a peripheral.

#### The Three Pillars of the Architecture

*   **Resources**: Passive data sources that the model reads for context.
    *   *Examples include file contents, database table schemas, and log streams.*
*   **Tools**: Operations the model can perform to take action.
    *   *Examples include committing code, sending messages, and restarting services.*
*   **Prompts**: Predefined templates the model can invoke to access specialized expertise.
    *   *One example is an expert analysis template built into a server.*

#### Practical Configuration

*   **Configuration file**: `claude_desktop_config.json` is the central configuration file.
*   **Combining data sources**: You can connect to multiple servers such as GitHub, SQLite, and Filesystem at once. By combining their capabilities, Claude can take on the work of a full-stack engineer or data analyst.

#### Custom Development

*   **MCPServer (Python, called FastMCP in 1.x)**: Its decorator-based approach speeds up development and makes it well suited to rapid prototyping.
*   **TypeScript SDK**: Provides type safety and works well for complex production servers.
*   **Design principles**: Keep tools atomic, describe them clearly, and handle errors appropriately.

### Developer Checklist

- [ ] **Environment setup**: Have I successfully connected Claude Desktop to a local folder through MCP?
- [ ] **Permissions**: I understand that MCP itself does not enforce isolation. Actual access depends on host approvals, the server implementation, process sandboxing, file system and API credentials, and the configured scope.
- [ ] **Combining servers**: Have I tried a task that spans multiple servers, such as asking Claude to query a database and then write the results to a local file?
- [ ] **Building extensions**: If I can’t find a ready-made server, can I quickly write a simple tool in Python and expose it to Claude?

### Next Chapter

MCP handles API connectivity, but many applications **have no API** or have APIs that are extremely difficult to use. To operate a legacy ERP system, a complex graphical application, or a simple web page, AI needs to **see the screen, click the mouse, and type on the keyboard like a person**.

➡️ [Chapter 5: Computer Use](../05_computer_use/README.md)

---

> 📝 **Found an error or have a suggestion?** Please open an [issue](https://github.com/yeasy/claude_guide/issues) or submit a [PR](https://github.com/yeasy/claude_guide/pulls).
