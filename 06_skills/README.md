# 第六章 Skills 技能系统

有些任务每次都要向 Claude 交代同样的流程、规范和注意事项。Agent Skills 把这些内容连同脚本、参考资料放进一个文件夹：平时 Claude 只看到名称和描述，任务匹配时才读取正文。

写好 Skill 的难点有两处：描述要让 Claude 在该用时用、不该用时不用；正文只写 Claude 不知道的内容，并把必须准确执行的步骤交给脚本。效果如何，要与不使用 Skill 时对比才能确定。

## 章节地图

- [6.1 什么是 Claude Skills](6.1_intro.md)：分层加载机制、实测效果，以及与 Projects、MCP 的分工。
- [6.2 Skills 的结构与组成](6.2_structure.md)：`SKILL.md` 格式、描述写法、创建流程，以及在 claude.ai、Claude Code 和 API 中的安装方式。
- [6.3 使用内置 Skills](6.3_builtin.md)：四个官方文档 Skill 与 `skill-creator`。
- [6.4 创建自定义 Skills](6.4_custom.md)：Claude Code 扩展字段、脚本示例、安全审查与组织分发。
- [6.5 Skills 组合与高级用法](6.5_combination.md)：多 Skill 协作、版本锁定，以及各产品面的运行环境差异。
- [6.6 调试与优化 Skills](6.6_debugging.md)：触发与执行问题的排查、减少上下文占用与效果评测。

---

➡️ [6.1 什么是 Claude Skills：模块化的专业能力扩展](6.1_intro.md)
