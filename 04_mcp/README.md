# 第四章 MCP 模型上下文协议

Claude 要读取公司的数据库、查看 GitHub 上的代码、向 Slack 发送消息，都需要有程序替它连接这些系统。MCP（Model Context Protocol，模型上下文协议）是 Anthropic 发起的开放标准，规定了 AI 应用怎样发现和调用这类程序，使同一个集成可以供多个应用使用。

协议只统一接口，不替你控制权限：一个 Server 能做什么，取决于它持有的凭据、自身的限制和宿主应用的审批。本章先讲协议，再讲配置、组合和开发，每一步都要考虑权限应当收在哪里。

## 章节地图

- [4.1 MCP 是什么](4.1_intro.md)：要解决的集成问题、协议的由来，以及免写配置的 Connectors
- [4.2 架构与核心概念](4.2_architecture.md)：Host、Client 与 Server 的分工，三类原语，传输、授权、版本协商，以及 Claude Code 的配置作用域
- [4.3 配置与实战](4.3_config.md)：在 Claude Desktop 中接入文件系统、SQLite、Git 和 GitHub，并排查故障
- [4.4 组合多个 MCP Server](4.4_practice.md)：代码审查、数据分析、故障排查三个场景，以及怎样落实只读权限
- [4.5 自定义 MCP Server](4.5_custom.md)：用 Python 和 TypeScript SDK 编写、测试和分发 Server

MCP 取回的内容怎样进入上下文，见 [13.3 上下文工程概览](../13_advanced/13.3_context_engineering.md)。MCP 在 OpenClaw 中的集成案例，见 [《OpenClaw 入门到精通》第 16.1 节](https://baohua.ai/books/openclaw_guide/zh/16_claude_ecosystem/16.1_claude_integration.html)。

---

➡️ [4.1 MCP 是什么：AI 世界的 USB-C](4.1_intro.md)
