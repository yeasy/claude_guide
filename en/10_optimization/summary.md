## Chapter Summary

In 2023, many teams first asked what an AI application could do. In production, they also need to know what each task costs and how quickly it can run. This chapter examined ways to reduce both cost and latency.

### Review of Key Concepts

#### Token Economics

*   Tokens are units of both billing and computation.
*   Haiku, Sonnet, and Opus form distinct pricing tiers.
*   Calculate the return on investment (ROI) before choosing a model. Avoid using more capability than the task requires.

#### Prompt Caching

*   Applications with long contexts benefit most from caching.
*   By identifying repeated prefixes, caching can significantly reduce the cost of repeated input and the time to first token. Actual gains depend on the cache hit rate, TTL, model, and proportion of output tokens.
*   Best practice: Place stable system prompts, tool definitions, and large blocks of background material before dynamic user input.

#### Context Management

*   A 200K or 1M context window offers plenty of room but can be expensive to use.
*   Sliding window: The simplest approach discards older exchanges.
*   Summarization: Summarize older exchanges.
*   Distillation: Extract only the state.

#### Routing and Cascading

*   Router: Dispatch requests by complexity. Send simple tasks to Haiku and complex ones to Opus.
*   Cascading: Let Haiku try first. Escalate to Sonnet only if Haiku fails (for example, if a unit test fails).

### Developer Checklist

- [ ] **Cache hits**: Does my application use prompt caching? Has the cache hit rate reached 50%?
- [ ] **Model tiers**: Am I using Sonnet for everything? Even for a simple task like extracting a name?
- [ ] **Cost monitoring**: Can I see yesterday's token usage and charges in real time?
- [ ] **Cleanup policy**: Has my context accumulated large amounts of irrelevant HTML source code or error logs?

### Next Chapter

Skills extend Claude’s expertise, MCP connects it to tools, and optimization reduces costs. What happens if a user asks for malware or tries to extract a database password through prompt injection?

[Chapter 11](../11_safety/README.md) covers **AI safety and ethics (Trust & Safety)**, an issue every AI application must address before launch.

➡️ [Safety and Ethics](../11_safety/README.md)

---

> 📝 **Found an error or have a suggestion?** Please open an [Issue](https://github.com/yeasy/claude_guide/issues) or submit a [PR](https://github.com/yeasy/claude_guide/pulls).
