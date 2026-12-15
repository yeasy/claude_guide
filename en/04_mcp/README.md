# Chapter 4: Model Context Protocol (MCP)

Anthropic introduced the Model Context Protocol (MCP) as an open standard for connecting Claude to external data sources and services.

---

## What Is MCP?

MCP gives AI applications a common interface to tools and resources, much as **USB-C** gives hardware a common connector. With appropriate permissions, Claude can perform several kinds of operations.

- Access the local filesystem
- Connect to databases
- Integrate with third-party services (GitHub, Slack, Google Drive, and others)
- Use custom tools

---

## Learning Objectives

- [ ] Understand MCP architecture and core concepts
- [ ] Configure and use MCP servers
- [ ] Become proficient with commonly used MCP servers
- [ ] Develop custom MCP servers

---

## Chapter Navigation

| Section | Topic |
|------|------|
| [4.1](4.1_intro.md) | What Is MCP? USB-C for AI |
| [4.2](4.2_architecture.md) | MCP Architecture and Core Concepts |
| [4.3](4.3_config.md) | Configuring and Using MCP Servers |
| [4.4](4.4_practice.md) | Working with Common MCP Servers |
| [4.5](4.5_custom.md) | Developing Custom MCP Servers |

---

> 💡 You can use MCP directly in Claude Desktop and Claude Code without writing any code.
>
> 💡 **Going further**: Want to learn how to use MCP as a data source for context engineering? See Section 13.3 of *Claude Technical Guide*, “An Overview of Context Engineering: From Prompt Engineering to Context Engineering.”

---

> **📚 Further reading**: For practical examples of integrating MCP into OpenClaw, see [Chapter 12 of *OpenClaw: From Beginner to Expert*](https://yeasy.gitbook.io/openclaw_guide). For more on combining MCP with context engineering, see [*The Definitive Guide to Context Engineering for Language Models*](https://yeasy.gitbook.io/context_engineering_guide).
