## Chapter Summary

**Skills** package domain knowledge and repeatable workflows so Claude can apply them to specialized tasks.

### Key Concepts

#### Definitions

*   **Skills = Instructions + Scripts + Resources**.
*   Unlike a simple prompt, a Skill is a **software package** that provides complete context and executable functionality.
*   The core principle is **on-demand loading**. Claude loads context only when needed, saving tokens and reducing distractions.

#### Skill Structure

*   A Skill is a folder.
*   **`SKILL.md`**: The core file. Its YAML frontmatter defines metadata and trigger words. The body defines the role and workflow.
*   **`references/` / `assets/`**: Supplementary references, assets, and knowledge files.
*   **`scripts/`**: Executable scripts.
*   **`examples/`**: Few-shot examples.

#### Levels of Application

*   **Built-in Skills**: Ready to use for creating and processing Excel, PowerPoint, Word, PDF, and other documents.
*   **Custom Skills**: Defined by organizations for internal compliance, proprietary software frameworks, and specialized business processes.

#### Composition and Orchestration

*   **Chaining**: Research -> Writing -> Compliance.
*   **Routing**: Automatically assign the task to the most appropriate expert Skill based on the user’s intent.

### Developer Checklist

- [ ] **Standard structure**: Does my Skill folder contain `SKILL.md`?
- [ ] **Sufficient examples**: Have I provided at least 3 few-shot examples to keep the output format consistent?
- [ ] **High cohesion**: Does my Skill focus on problems in a single domain, or does it try to cover everything?
- [ ] **Clear documentation**: If this is an internal Skill, have I attached the latest internal documentation?

### Next Chapter

Software development offers a practical test of how far Skills can automate a workflow.
Can Claude write reliable, maintainable code and find and fix its own bugs?

[Chapter 7](../07_coding/README.md) examines how developers use **agentic coding** to do this.

➡️ [Agentic Coding](../07_coding/README.md)

---

> 📝 **Found an error or have a suggestion?** Please open an [Issue](https://github.com/yeasy/claude_guide/issues) or submit a [PR](https://github.com/yeasy/claude_guide/pulls).
