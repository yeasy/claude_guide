# Chapter 3: Tools

Tools let Claude request information and actions from external systems. An application can use these requests to query databases, run calculations, or send messages.

---

## Why Use Tools?

Each tool addresses a limitation of the model when used on its own.

| Limitation | Solution |
| ------- | ----------- |
| Cannot access the internet | Call a search API |
| Can make calculation errors | Use a calculator tool |
| Cannot access databases | Use a database query tool |
| Does not know the current time | Call a time API |
| Cannot send messages | Call an email or messaging API |

---

## Learning Objectives

- [ ] Understand how tools work
- [ ] Define tool schemas
- [ ] Handle tool calls and return results
- [ ] Orchestrate multiple tools
- [ ] Identify when advanced tool features are useful

---

## Chapter Guide

| Section | Topic |
| --------------------------- | ------------ |
| [3.1](3.1_overview.md) | Tools and How They Work |
| [3.2](3.2_schema.md) | Defining Tool Schemas |
| [3.3](3.3_results.md) | Handling Tool Call Results |
| [3.4](3.4_orchestration.md) | Orchestrating Multiple Tools and Complex Workflows |
| [3.5](3.5_programmatic.md) | Advanced Features: Programmatic Tool Calling |
| [3.6](3.6_tool_search.md) | Managing Large Tool Libraries with Tool Search |
| [3.7](3.7_structured_outputs.md) | Structured Outputs: Ensuring Reliable Response Formats |

---

> 💡 This chapter requires API access. If you use only the claude.ai web interface, you can get similar capabilities through [MCP](../04_mcp/README.md).
