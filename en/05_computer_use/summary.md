## Chapter Summary

Computer Use lets Claude interact with software through its graphical interface.

### Key Concepts

#### When to Use a Graphical Interface

*   **APIs and GUIs**. APIs provide programmatic access. When a usable API is missing, Computer Use can operate the same interface a person would use. The 99% estimate in Section 5.1 illustrates the scale of the problem.
*   **Visual recognition**. A description such as “Click the blue login button” can survive interface changes that invalidate a fixed selector such as `#login-btn-v2`. Verify results with screenshots and use retries, logs, and human confirmation as appropriate.

#### How It Works

*   Computer Use follows an **OODA loop**: Observe (screenshot) -> Orient (vision model) -> Decide (ReAct) -> Act (mouse/keyboard).
*   **Three Core Tools**: Claude’s basic toolkit consists of `computer` (mouse and keyboard control), `bash_20250124` (command line), and `text_editor_20250728` / `str_replace_based_edit_tool` (text editing).

#### Safety First

*   Desktop access exposes the applications and data available in the session.
*   **Docker isolation** is the minimum requirement. Never run Computer Use directly on a host without isolation.
*   **Human-in-the-loop (HITL) oversight**. Require confirmation before critical operations.

#### Best Practices

*   **Hybrid architecture**. Use SQL to query a database directly when possible. Reserve Computer Use for steps that require interaction with a graphical interface.
*   **Prompt Engineering**: In this mode, prompts need additional details such as screen resolution and descriptions of visual features (visual grounding).

### Developer Checklist

- [ ] **Sandbox**: Am I running the demo in Docker rather than directly on my personal MacBook?
- [ ] **Access Controls**: Have I restricted the container’s network access to prevent data leaks?
- [ ] **Cost Awareness**: Am I aware that screenshots consume a large number of tokens at every step?
- [ ] **Fault Tolerance**: Does my code include `try-retry` logic to handle slow UI loading or clicks that have no effect?

### Next Chapter

With Computer Use, Claude is like a new intern who can read the screen and click the mouse.
To take on more specialized roles, Claude also needs domain-specific skills, such as writing high-quality Python code or articles that follow SEO guidelines.

The next chapter introduces **Skills**, which give Claude these capabilities.

➡️ [Chapter 6: The Skills System](../06_skills/README.md)

---

> 📝 **Found an error or have a suggestion?** Submit an [issue](https://github.com/yeasy/claude_guide/issues) or a [PR](https://github.com/yeasy/claude_guide/pulls).
