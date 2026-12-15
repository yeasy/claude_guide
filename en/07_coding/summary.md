## Chapter Summary

Agentic coding changes how developers divide work with an AI assistant.
A copilot helps write code. An agent can take responsibility for a task, carry it out, and check the result.

### Key Concepts

#### Claude’s Role

*   **Languages**. Claude works with a range of programming languages, from Rust to Fortran.
*   **Project context**. A 1M-token context window can accommodate the core logic of an entire project, which helps with system-wide refactoring.

#### Toolchain

*   **Claude Code CLI**: The `claude` command gives AI access to the file system and shell, enabling a continuous cycle of coding, testing, and fixing.
*   **IDE Integration**: Cursor and VS Code plugins improve the AI’s awareness of its working context.

#### Workflow Changes

```mermaid
graph LR
    classDef human fill:#1565C0,stroke:#333,stroke-width:2px,color:white,font-weight:bold
    classDef ai fill:#E65100,stroke:#333,stroke-width:2px,color:white,font-weight:bold
    classDef test fill:#2E7D32,stroke:#333,stroke-width:2px,color:white,font-weight:bold
    classDef fail fill:#F44336,stroke:#333,stroke-width:1px,color:white

    H["Human<br/>Write Tests"]:::human -->|Test Specs| A["AI (Claude)<br/>Write Code"]:::ai
    A -->|Implementation| T["Run Tests<br/>& Verify"]:::test
    T -->|"❌ Fail"| R1["Refine Tests"]:::fail
    T -->|"❌ Fail"| R2["Retry Code"]:::fail
    R1 -.-> H
    R2 -.-> A
    T -->|"✅ All Pass"| S(["🚀 Ship It!"])
```

**Figure 7-1: The TDD 2.0 Cycle for Agentic Coding**

*   **TDD 2.0**: Humans write the tests, and AI writes the implementation. Using test cases to keep AI on track is currently the most reliable development approach.
*   **Legacy Refactoring**: AI can clean up, annotate, and modernize legacy code that no one dares to touch.

#### Principles for Success

*   **Context Is King**: Give AI accurate, relevant context. Don’t make it guess.
*   **Trust but Verify**: AI is capable but imperfect. That makes code review even more important. Look for logic flaws and security risks as well as bugs.

### Developer Checklist

- [ ] **Tool setup**: Have I installed the `claude-code` CLI and configured `CLAUDE.md`?
- [ ] **Environment integration**: Can I invoke Claude smoothly from my IDE (VS Code/Cursor)?
- [ ] **Collaboration**: Have I tried the TDD approach where I write the tests and Claude writes the code?
- [ ] **Safety awareness**: When using automatic mode (`--permission-mode auto`) in the CLI, do I understand the consequences of each operation, especially `rm` and `git push`?

### Next Chapter

So far, we’ve looked at how to use a single agent. Imagine a company staffed entirely by AI agents.
One agent manages the product, one handles the back end, one handles the front end, and one runs tests. They need to communicate and review one another’s work.
This is how **multi-agent systems** work.

[**Chapter 8**](../08_agent/README.md) introduces **agent architecture** design.

➡️ [Designing Agent Architectures](../08_agent/README.md)

---

> 📝 **Found an error or have a suggestion?** Please open an [issue](https://github.com/yeasy/claude_guide/issues) or submit a [PR](https://github.com/yeasy/claude_guide/pulls).
