# Chapter 13: Advanced Capabilities: Emerging Claude Features and Context Engineering

Models change every few months, and even the largest window cannot hold everything. To keep an application working over time, you need to answer two questions: how to tell that a new model is worth switching to and will not break anything, and what the model should see in each request.

The first three sections cover migration, long conversations, and context engineering. The Python examples in Sections 13.2 and 13.3 can be tested with local stand-ins, without an API key. The last section looks at Anthropic’s research into what happens inside its models.

## Chapter Map

- [13.1 The Claude 5 Family: Current Models and Migration Evaluation](13.1_claude5_preview.md): how the current models differ, what to change when migrating to 5.6, and how to evaluate an upgrade.
- [13.2 A Practical Guide to Managing Long Conversations](13.2_infinite_chats.md): keeping the full history in the application and sending only the checkpoint, relevant excerpts, and recent turns.
- [13.3 Context Engineering Overview](13.3_context_engineering.md): using four kinds of techniques—write, select, compress, and isolate—to build document Q&A with citations.
- [13.4 Interpreting Model Internals](13.4_model_interpretability.md): how emotion vectors influence behavior, and why the assistant seems human.

Chapter 12 is reserved for the appendices, so the main text goes from Chapter 11 straight to Chapter 13.

---

➡️ [13.1 The Claude 5 Family: Current Models and Migration Evaluation](13.1_claude5_preview.md)
