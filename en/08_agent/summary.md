## Chapter Summary

Agent engineering extends a conversational model into a system that can plan, act, and check its work independently.

### Key Concepts

#### Components of an Agent

*   **Brain (LLM)**: The central decision maker. For new projects, start by evaluating Claude Sonnet 5.6. For existing Sonnet 4.6, Sonnet 5, and Sonnet 5.5 workloads, follow the migration checklist and roll out upgrades gradually.
*   **Planning (ReAct/Plan-Solve)**: Determines whether the agent decides one step at a time or plans ahead before acting.
*   **Memory (RAG/VectorDB)**: Gives the agent long-term memory beyond the limits of its context window.
*   **Action (MCP)**: Lets the agent interact with the outside world.

#### Dual-System Thinking

*   **System 1 (LLM)**: Fast, intuitive responses.
*   **System 2 (Running Code/Extended Thinking)**: Slower, logical verification.
*   Future agents will inevitably combine both systems, using System 1 to generate proposals quickly and System 2 to review them rigorously.

#### Multiagent Collaboration

*   **Multi-Agent Systems**: Agents specialize in different tasks. Three simple prompts for a Coder, Reviewer, and Writer are preferable to one elaborate prompt that tries to do everything.
*   **Orchestration**: Both hierarchical and handoff-based orchestration depend on clear rules for **sharing state** and **defining boundaries**.

### Developer Checklist

- [ ] **Pattern selection**: Is my task exploratory (use ReAct), or does it have a clear path to completion (use Plan-and-Solve)?
- [ ] **Memory design**: Does my agent really need to remember what happened three days ago? If so, have I configured a vector database?
- [ ] **Infinite loop prevention**: Have I set a maximum iteration count, such as forcing termination after more than 10 rounds of back-and-forth?
- [ ] **Cost monitoring**: When enabling Extended Thinking or multiple agents, have I calculated the token cost per task?

### Next Chapter

The next chapter examines several real-world **enterprise application case studies** to show how these agent architectures improve productivity in practice.

➡️ [Enterprise Application Case Studies](../09_practical/README.md)

---

> 📝 **Found an error or have a suggestion?** Please submit an [Issue](https://github.com/yeasy/claude_guide/issues) or a [PR](https://github.com/yeasy/claude_guide/pulls).
