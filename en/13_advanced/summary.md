## Chapter Summary

**Models keep changing. What lasts is your own evaluation set, a complete history, and carefully selected context.**

- **Migration evaluation (13.1)**: first fix the parameters that return a 400 error when coming from your current model. Then fix a baseline, change only the model, compare effort levels, and roll out to a small share of traffic with rollback conditions written in advance. Compare cost per success.
- **Long conversations (13.2)**: keep the full history in the application and send only the checkpoint, relevant excerpts, and recent turns. While the history still fits and gaps between turns are short, prompt caching alone is simpler. For very long conversations, the cost of a fixed window grows only linearly with the number of turns.
- **Context engineering (13.3)**: send only material relevant to the task, label its source, and keep it apart from instructions. When there is no evidence, say so. When an answer is wrong, check retrieval first, then the answer.
- **Interpretability (13.4)**: experiments show that emotion vectors influence the behavior of Claude Sonnet 4.5, not always leaving a trace in the output. The persona selection model explains the assistant’s human-like behavior by the characters learned in pretraining. Both leave open questions.

This is the end of the main text. Use the appendices to look up interfaces, terms, prices, and model changes.

➡️ [Appendices](../12_appendix/README.md)
