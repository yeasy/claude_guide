## Chapter Summary

**Compare costs by what it takes to complete a task: reduce and reuse input first, then send the request to the cheapest model that can get it right the first time.**

- **Billing (10.1)**: Input, cache writes, cache reads, and output are priced separately, and thinking is billed as output. Retries, refusals, and growing history are the easiest costs to miss. Batch processing halves the price of work that is not time-sensitive.
- **Prompt caching (10.2)**: The prefix must match exactly, and the breakpoint belongs on the last block that does not change. A 5-minute cache pays for itself after one read and a 1-hour cache after two. Check `usage` to see whether requests actually hit.
- **Context (10.3)**: Reduce what enters the context, then cache, and only then clear, compact, or retrieve. The later techniques lose information, so write decisions to a file before compacting.
- **Routing and cascading (10.4)**: Route by rule when the task type is known, and cascade only when results can be verified automatically. Failed cheap attempts are billed too. If the escalation rate is too high, go straight to the stronger model.

With costs under control, the application still has to withstand malicious input and avoid leaking data or overstepping its permissions. The next chapter covers safety and compliance.

➡️ [Chapter 11: Safety and Ethics](../11_safety/README.md)
