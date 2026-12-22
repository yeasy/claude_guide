# 第七章 Agentic Coding 与 Claude Code

Agentic Coding（智能体编程）是把一项完整的开发任务交给智能体：它自行阅读代码、修改文件、运行命令，并根据结果继续调整。Claude Code 是 Anthropic 提供的编程智能体，可以在终端、IDE、桌面应用和网页中使用，也可以通过 SDK 集成到自己的程序里。

智能体能做的事越多，越需要回答三个问题：它是否看到了必要的上下文，它可以执行哪些操作，以及由什么来证明任务已经完成。本章各节都围绕这三个问题展开。

## 章节地图

- [7.1 Claude 作为编程助手](7.1_assistant.md)：适合交给 Claude 的编程工作、提示词写法和常见错误。
- [7.2 Claude Code CLI 入门与基础运维](7.2_cli.md)：安装、认证、`CLAUDE.md`、上下文管理和权限模式。
- [7.3 Agent SDK 集成](7.3_sdk.md)：在 Python 和 TypeScript 程序中调用智能体，并检查运行结果。
- [7.4 IDE 集成与工作流](7.4_ide.md)：官方扩展、其他编辑器和编辑器中的工作方法。
- [7.5 自主编码实践与案例](7.5_practical.md)：新功能、重构、补测试和一个非编程任务。
- [7.6 Claude Code 高阶特性与多端生态](7.6_advanced.md)：并行会话、子智能体、Hooks、沙箱和自动循环。
- [7.7 云端定时任务：Claude Code 自动化](7.7_routines.md)：在云端按时间、API 调用或 GitHub 事件运行任务。
- [7.8 Cowork：面向全员的智能体工具](7.8_cowork.md)：面向非开发者的使用方式、适用范围和权限管理。

系统学习提示词写法，可以阅读[《大模型提示词工程指南》](https://baohua.ai/books/prompt_engineering_guide/)；把编程智能体用于需求澄清、独立验证和安全发布，可以阅读[《AI 时代的软件工程》](https://baohua.ai/books/ai_software_engineering_guide/)。

---

➡️ [7.1 Claude 作为编程助手](7.1_assistant.md)
