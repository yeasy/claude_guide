# Chapter 10: Cost Optimization and Performance Tuning

The cost of a request depends on three things: how many tokens you send, how many of them can be read from cache, and which tier of model handles them. This chapter starts with billing, then covers caching, context length, and model routing.

Judge an optimization by the total cost of completing a task, not by the price of a single request. Retries, escalations, and human rework caused by a cheaper setup all belong in that total.

## Chapter Map

- [10.1 How Token-Based Billing Works and How to Model Costs](10.1_pricing.md): which tokens make up the bill, how thinking, refusals, and retries count, and when to use batch processing.
- [10.2 Prompt Caching](10.2_caching.md): where to put breakpoints, what invalidates a cache, and how many reuses pay for a write.
- [10.3 Context Window Management](10.3_context_mgmt.md): what to try first as context grows, and what to watch before and after compaction.
- [10.4 Model Selection and Routing Strategies](10.4_selection.md): routing by task, escalating on failure, and the escalation rate at which you should go straight to the stronger model.

---

➡️ [10.1 How Token-Based Billing Works and How to Model Costs](10.1_pricing.md)
