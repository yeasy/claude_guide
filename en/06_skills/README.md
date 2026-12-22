# Chapter 6: The Skills System

Some tasks require you to explain the same process, standards, and caveats to Claude every time. Agent Skills put that material in a folder together with scripts and reference files. Claude normally sees only the name and description, and reads the rest when a task calls for it.

Two things make Skills hard to write well. The description must lead Claude to use the Skill when it applies and leave it alone when it does not. The body should contain only what Claude does not already know, with any step that must be exact handed to a script. Only a comparison with and without the Skill shows whether it helps.

## Chapter Map

- [6.1 What Are Claude Skills?](6.1_intro.md): layered loading, measured results, and how Skills relate to Projects and MCP.
- [6.2 Structure and Components of Skills](6.2_structure.md): the `SKILL.md` format, writing descriptions, the creation workflow, and installation on claude.ai, Claude Code, and the API.
- [6.3 Using Built-in Skills](6.3_builtin.md): the four official document Skills and `skill-creator`.
- [6.4 Creating Custom Skills](6.4_custom.md): Claude Code extension fields, a script example, security review, and distribution within an organization.
- [6.5 Combining Skills and Using Advanced Techniques](6.5_combination.md): using several Skills together, version pinning, and runtime differences between products.
- [6.6 Debugging and Optimizing Skills](6.6_debugging.md): diagnosing triggering and execution problems, reducing context use, and measuring results.

---

➡️ [6.1 What Are Claude Skills? Adding Specialized Capabilities with Modules](6.1_intro.md)
