## Chapter Summary

**Start by working out which capabilities a task needs, then evaluate suitable models on your own samples. Neither reputation nor unit price is a good enough basis for the choice.**

- **Company and principles (1.1)**: Anthropic is a public benefit corporation that trains its models against a public constitution. Constitutional AI reduces harmful output but does not replace protection in the application.
- **Model family (1.2)**: Opus favors capability, Haiku favors low latency and cost, and Sonnet sits between them. Fable has the highest ceiling. All current models use adaptive thinking by default.
- **Core capabilities (1.3)**: Text, code, vision, tools, computer use, and skills each have limits. Memory, scheduled runs, and fact checking have to come from product features or your application.
- **Choosing a model (1.4)**: Test Sonnet 5.6 first for well-scoped tasks and Haiku 5.5 first for simple, high-volume ones. When unsure, use Opus 5.6. Compare the cost per completed task.
- **Quickstart (1.5)**: Check `stop_reason` before reading a response, then select text by block type.

Once you have a model, the quality of the output depends mostly on how clearly the prompt is written.

➡️ [Chapter 2: Core Prompt Engineering Techniques](../02_prompt/README.md)
