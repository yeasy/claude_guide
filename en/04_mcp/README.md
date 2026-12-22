# Chapter 4: Model Context Protocol (MCP)

For Claude to read a company database, look at code on GitHub, or post to Slack, some program has to connect to those systems on its behalf. The Model Context Protocol (MCP), an open standard started by Anthropic, defines how AI applications discover and call such programs, so that one integration can serve many applications.

The protocol standardizes the interface. It does not control permissions for you. What a server can do depends on the credentials it holds, its own restrictions, and the approvals enforced by the host application. This chapter covers the protocol first, then configuration, combining servers, and building your own, and asks at each step where permissions should be enforced.

## Chapter Map

- [4.1 What Is MCP?](4.1_intro.md): The integration problem it solves, where it came from, and Connectors, which need no configuration file
- [4.2 Architecture and Core Concepts](4.2_architecture.md): How hosts, clients, and servers divide the work, the three primitives, transports, authorization, version negotiation, and configuration scopes in Claude Code
- [4.3 Configuration and Use](4.3_config.md): Connecting Claude Desktop to a file system, SQLite, Git, and GitHub, and troubleshooting the connection
- [4.4 Combining Multiple MCP Servers](4.4_practice.md): Code review, data analysis, and incident investigation, plus how to enforce read-only access
- [4.5 Custom MCP Servers](4.5_custom.md): Writing, testing, and distributing servers with the Python and TypeScript SDKs

For how content retrieved over MCP enters the context, see [13.3 Context Engineering Overview](../13_advanced/13.3_context_engineering.md). For an integration example in OpenClaw, see [Section 16.1 of *OpenClaw Guide*](https://baohua.ai/books/openclaw_guide/en/16_claude_ecosystem/16.1_claude_integration.html).

---

➡️ [4.1 What Is MCP? USB-C for AI](4.1_intro.md)
