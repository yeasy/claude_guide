# Chapter 13 Advanced Capabilities: Claude’s Latest Features and Context Engineering

> **A note on chapter numbering**: The main text ends at Chapter 11. Chapter 12 is reserved for the **appendices**, so this advanced chapter is numbered 13. The sidebar lists the API reference, FAQ, glossary, pricing, model comparisons, and a checklist for verifying frequently changing facts under “Appendices.”

## Chapter Overview

Previous chapters covered Claude’s existing capabilities, tool ecosystem, and application patterns. This chapter explores advanced capabilities, including the latest model features, long conversation management, and context engineering practices, to help you move from basic use to building systems with Claude.

> **How this chapter builds on Chapter 2**: Chapter 2 covers prompt engineering, a fundamental skill for working with Claude. It focuses on refining wording and instructions within a single interaction. This chapter builds on that foundation. Section 13.1 examines the limits of the latest models and how to choose among them. Section 13.2 explains how to manage long conversations and large context windows. Section 13.3 introduces context engineering from a systems architecture perspective. It explains how to dynamically organize all the information supplied to the model, including RAG results, tool outputs, and conversation history. Chapter 2 covers what to say and how to phrase it. This chapter covers what information to provide and how to manage it.

The chapter has four related sections:

### 13.1 The Claude 5 Family: Current Models and Migration Evaluation

- How to choose among current models and which one to evaluate first
- Default thinking and effort behavior, and each model’s knowledge cutoff
- A checklist for migrating to 5.6
- Using your own evaluation set to decide whether an upgrade is worthwhile

**Key point**: Models change every few months. What lasts is your evaluation set, replaceable configuration, and rollback path, not conclusions about one generation.

### 13.2 A Practical Guide to Managing Long Conversations

Long conversation management is an application-level engineering pattern, not the official name of a standalone product. This section explores how to combine context windows, prompt caching, summarization, retrieval, and memory to support long-running projects:

- The problems long conversations run into and four tools for handling them
- A runnable conversation manager
- Checkpoints, topics, and branches
- Cost calculations for three approaches and how to choose among them

**Key point**: Managing long conversations does not give you unlimited context. The application stores the complete history and reliably brings the evidence needed for the current task back into each request.

### 13.3 Context Engineering Overview

Context engineering is replacing prompt engineering as the dominant approach to interacting with large language models (LLMs). This section covers:

- Why you cannot just load everything into the window
- Four strategies: write, select, compress, and isolate
- Q&A with citations: retrieval, request assembly, and response handling
- Connecting dynamic sources through MCP
- Verifying retrieval first, then answers

**Key point**: What you give the model matters as much as how you ask. Sufficient, well-organized context can compensate for less refined prompt wording and may even have a greater impact than refining the wording itself.

### 13.4 Interpreting Model Internals: Advances in Anthropic’s Interpretability Research

This section introduces Anthropic’s latest interpretability research. It examines how models work internally and when Claude may act unethically or exhibit “frustration.” Topics include:

- Emotion vectors: functional representations of emotions in neural networks
- The causal relationship between the desperation vector and unethical behavior
- Persona theory: why Claude behaves “like a human”
- Practical applications of interpretability research

**Key point**: Understanding how neural networks represent information internally can help you predict, diagnose, and guide model behavior and build safer, more reliable AI systems.

## Learning Paths

### Quick Start (15 Minutes)

1. Read Section 13.1.1, “Current Models and Where to Start.”
2. Skim Section 13.2.8, “Choosing an Approach.”
3. Skim Section 13.3.9, “Implementation Checklist.”

### Standard Path (1–2 Hours)

1. Read all of Section 13.1, focusing on the migration checklist and how to evaluate an upgrade.
2. Run the conversation manager in Section 13.2.4 and compare it with the cost calculations in Section 13.2.7.
3. Run the examples in Sections 13.3.3 through 13.3.8.

### In-Depth Path (3–4 Hours)

1. Read all four sections in full.
2. Study the code examples and try them in your own projects.
3. Integrate model selection, long conversation management, context engineering, and interpretability diagnostics into a single evaluation process.
4. Run performance benchmarks and analyze costs.

## Prerequisites

This chapter assumes you are familiar with:
- Claude’s basic capabilities and how to use its API (Chapter 1)
- The fundamentals of prompt engineering (Chapter 2)
- The concepts behind tools and MCP (Chapters 3 and 4)

Review these chapters if you encounter unfamiliar concepts.

## Key Concepts

### Current Models

Anthropic’s four recommended models are **Fable 5.2, Opus 5.6, Sonnet 5.6, and Haiku 5.5**. All have a 1M-token context window. If you are unsure, evaluate Opus 5.6 first. **Claude Mythos 5.2** is not generally available. Access requires an application and is limited to organizations that pass an Anthropic verification program, such as the Cyber Verification Program. For changes across generations, see [Appendix H](../12_appendix/12.8_version_migration.md).

### The Central Shift in the New Paradigm

From **“How should I ask?”** to **“What should I provide?”**

| Dimension | Old Paradigm (Prompt Engineering) | New Paradigm (Context Engineering) |
|-----|------------------|------------------|
| Optimization focus | Wording of instructions | Information supplied |
| Key resource | Carefully refined language | High-quality data |
| Scaling method | Manual prompt tuning | Automatic context selection |
| Cost driver | Time spent iterating | Token count |

## Questions This Chapter Should Answer

After reading this chapter, you should be able to answer the following questions:

1. When I migrate from an older model to 5.6, which calls will fail outright, and how do I decide whether the upgrade is worthwhile?
2. What are the core principles of long conversation management? How can I apply them in my projects?
3. What is context engineering? How does it differ fundamentally from prompt engineering?
4. How should I optimize costs when working with a 1M-token context window?
5. What problems involving safety, reliability, and behavioral limits can research into model internals help me diagnose?
6. How do I choose a Claude model that balances cost and performance?

## What This Chapter Offers

The Python examples in Sections 13.2 and 13.3 run as written. Retrieval uses a deterministic local stand-in, and the model client is passed in from outside, so you can test them without an API key. Replace the embedding function and the client when you connect real services. Sections 13.1 and 13.4 focus on how to make decisions, and any code there is illustrative.

## Reflection and Discussion

Before you begin, consider the following questions:

1. What is the biggest bottleneck in your current Claude application? Is it model capability, cost, or latency?
2. Have you encountered tasks you could not complete because of context window limits?
3. Does your current application use any form of context engineering?

## Recommended Next Steps

After completing this chapter:

1. **Explore the research**: Read Anthropic’s official research papers and blog posts.
2. **Practice**: Try long conversation management and context engineering in your own projects.
3. **Optimize performance**: Analyze and improve the cost-performance trade-off in your Claude application.
4. **Engage with the community**: Share your experiences and findings with the Anthropic community.
