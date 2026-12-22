## Chapter Summary

## Review of Key Points

### 13.1 The Claude 5 Family: Current Models and Migration Evaluation

| Model | Role | Input / output (per million tokens) | Tasks to evaluate it on first |
|-----|------|------|--------|
| Claude Haiku 5.5 | Lightweight and fast | $0.10/$0.50 ($0.50/$2.50 for prompts over 100K tokens) | Real-time, high-volume work |
| Claude Sonnet 5.6 | General-purpose workhorse | $2.00/$10.00 | Well-scoped coding and agent tasks |
| Claude Opus 5.6 | Anthropic’s recommended starting point | $4.00/$20.00 | Long-running coding and in-depth reasoning |
| Claude Fable 5.2 | Highest capability | $8.00/$40.00 | Tasks where Opus still falls short. Test refusals and fallbacks separately |

- Thinking is always on for Fable 5.2, Opus 5.6, and Sonnet 5.6, and only `effort` adjusts its depth. On Haiku 5.5, you can turn it off at `high` or below.
- Moving from 5.5 to 5.6 does not change unit prices, but it brings breaking changes in API behavior. Check every call site against the list first.
- Judge an upgrade by pass rate and cost per success on your own evaluation set. Then roll it out gradually and keep a rollback path.

### 13.2 A Practical Guide to Managing Long Conversations

- The application stores the full history. Each request carries only the checkpoint, the latest turns, and relevant excerpts.
- Write key decisions into a checkpoint. Do not assume the model remembers the entire history.
- For short conversations, use prompt caching. Consider sending only a relevant window when the history is very long and each question touches a small part of it.

At Opus 5.6 prices, with 200 tokens per question, 300 per answer, and 10 turns per visit (see Section 13.2.7 for the calculation):

| Turns | Resend full history | Full history with caching | Relevant window only |
|------|--------------|----------------|--------------|
| 50 | $3.19 | $0.85 | $1.78 |
| 500 | $256.90 | $46.70 | $19.24 |

### 13.3 Context Engineering Overview

- **Write**: State the role, boundaries, and output requirements in the system prompt. Include only what the model does not already know.
- **Select**: Retrieve material relevant to the question, set a minimum relevance score, and say so when nothing is found.
- **Compress**: Summaries, structured extraction, and deduplication all lose information. Keep key figures and exact quotations.
- **Isolate**: Label the source of every passage. Treat external content as data, not as instructions.

Use retrieval over a prebuilt index when documents are stable and queries depend on semantic matching. Use MCP to fetch data live when it changes quickly or requires exact queries. When verifying, first check whether the right material was found, then whether the answer is grounded in it.

### 13.4 Interpreting Model Internals

#### Key Points

- **Engineering implications of interpretability research**: Understanding internal mechanisms such as emotion vectors and persona representations helps engineers anticipate capability limits and failure modes beyond what black-box tuning alone can reveal.
- **Anthropic’s published work**: Interpretability research continues to advance, particularly on emotion vectors, including causal steering experiments with the desperation vector, and the persona selection model. Consult Anthropic’s official publications for the papers and blog posts (see the verified links at the end of the section).
- **Implications for application developers**: Interpretability findings can guide prompt design and safety guardrails, but they do not guarantee model behavior.

## Practical Checklist

### Immediate Actions

- [ ] Evaluate whether your application uses the best model for its needs.
- [ ] Set up cost monitoring and performance benchmarks.
- [ ] Trim the system prompt and remove what the model already knows.
- [ ] Plan context optimization for your RAG system.
- [ ] Develop a strategy for managing long conversations.

### Medium-Term Plans (3–6 Months)

- [ ] Implement RAG retrieval and context selection.
- [ ] Define metrics for evaluating context quality.
- [ ] Develop a routing strategy for multiple models.
- [ ] Implement prompt caching to reduce costs.
- [ ] Thoroughly evaluate where long conversation management is useful.

### Ongoing

- [ ] When a new model is released, use the checklist in Section 13.1 to decide whether to migrate.
- [ ] Add requests that failed in production to the evaluation set.
- [ ] Expand MCP integration as needed to retrieve context dynamically.

## Frequently Asked Questions

### Q1: Should I upgrade as soon as a new model is released?

**A**: Not immediately, but evaluate it soon. First make models interchangeable, routing configurable, and costs visible. Then follow the same steps for every upgrade:
1. Compare the old and new models offline on your own evaluation set.
2. Check API parameters, pricing, and safety limits.
3. Roll out the change to a small share of traffic for critical applications.
4. Keep rollback and fallback strategies in place.

### Q2: Would long conversation management help me?

**A**: Yes, if any of the following apply to your application:
- Users need continuity across dozens of messages.
- Users need to revisit and cite earlier discussions.
- The application tracks long-term projects.
- Users need to develop complex ideas incrementally.

### Q3: Should I use Haiku or Sonnet?

**A**: Use this decision matrix:

| Scenario | Recommendation |
|-----|-----|
| QPS > 100, low latency | Haiku |
| Standard tasks, balanced performance | Sonnet |
| Complex reasoning, high quality | Opus 5.6 |
| Unsure | Run a small-scale benchmark |

### Q4: Is context engineering harder than prompt engineering?

**A**: It requires different skills, but it is no harder. Context engineering offers several advantages:
- It relies more on data, which makes optimization easier.
- It usually offers more room for improvement. Optimizing what you provide often has more impact than refining how you ask.
- It can be automated.
- It lends itself to team collaboration.

### Q5: How do MCP and RAG relate to each other?

**A**:
- **MCP**: Provides access to dynamic, real-time context sources such as databases, APIs, and file systems.
- **RAG**: Retrieves and synthesizes information from static knowledge bases.
- **Together**: MCP retrieves the data, and RAG processes and presents it.

## Further Reading

### Official Resources

- [Anthropic Technical Blog](https://www.anthropic.com/news)
- [Claude API Documentation](https://platform.claude.com/docs)
- [MCP Specification](https://modelcontextprotocol.io)

### Key Papers

- Constitutional AI (CAI)
- Scaling Laws for Neural Language Models
- Attention Is All You Need

### Tools and Frameworks

- LangChain - A framework for developing LLM applications
- LlamaIndex - A data indexing framework
- Anthropic SDK (Python/TypeScript)

## Summary

This chapter addresses three questions: which model to choose, which history to keep, and what material to supply. The answers come from your own evaluation set and actual usage, not from general conclusions. Section 13.4 explains the internal origins of these capabilities and risks. It can help you diagnose problems, but it does not replace evaluation.

---

**End of Chapter**

Suggested next reading: Return to Chapter 1 and reconsider Claude’s capabilities and usage patterns from a new perspective.
---

> 📝 **Found an error or have a suggestion?** Open an [Issue](https://github.com/yeasy/claude_guide/issues) or submit a [PR](https://github.com/yeasy/claude_guide/pulls).
