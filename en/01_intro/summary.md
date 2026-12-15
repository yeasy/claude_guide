## Chapter Summary

This chapter covered Claude's history, design priorities, and core capabilities.

### Key Concepts

#### Safety Principles

Anthropic's public benefit mission and its use of **Constitutional AI** help make Claude safe, controllable, and less prone to hallucinations. These qualities are a major reason enterprises trust Claude.

#### Three Model Tiers

The three main tiers suit different workloads.
*   **Opus** prioritizes reasoning and writing quality for research and creative work where cost is secondary.
*   **Sonnet** balances speed and reasoning ability for coding and agent workflows.
*   **Haiku** prioritizes fast, low-cost responses for simple tasks and high concurrency.

#### Capabilities

Claude can do much more than chat:
*   It can **see** (Vision). It interprets charts and user interfaces.
*   It can **write** (Text/Code). Some Opus and Sonnet models support a 1M-token context window. Check the official model pages for the limits of lightweight models.
*   It can **act** (Tools/Computer Use). It can search the web, query databases, and even control a mouse and keyboard directly.
*   It can **adapt** (Skills). Loading skill packages lets it quickly take on specialized roles.

#### Choosing a Model

Choose a model based on your use case:
*   **Just starting development?** Start with Sonnet. Follow the [1.5 Five-Minute Quickstart](1.5_quickstart.md) to make your first API or CLI request.
*   **Looking to cut costs?** Try switching simpler parts of the workload to Haiku.
*   **Looking for better results?** Use Opus at critical steps.
*   **Still too expensive?** Refine your prompt or use Prompt Caching.

### If You Remember Only One Thing

> **Claude is an intelligent collaborator with “eyes” (vision) and “hands” (tools and computer use). Its model tiers offer different combinations of intelligence and speed (Opus/Sonnet/Haiku, plus the more capable Fable family since June 2026).**

### What's Next

The next question is **how do you use Claude effectively?**

As a rule of thumb, how you frame a coding, writing, or analysis task can account for as much as 80% of the quality of the result. Chapter 2 explains how to apply **prompt engineering** to these tasks.

➡️ [Chapter 2: Core Prompt Engineering Techniques](../02_prompt/README.md)

---

> 📝 **Found an error or have a suggestion?** Please open an [issue](https://github.com/yeasy/claude_guide/issues) or submit a [PR](https://github.com/yeasy/claude_guide/pulls).
