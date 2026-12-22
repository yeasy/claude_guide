# Epilogue: From Tool to Partner

This book began with conversations and prompts. It then had Claude call tools and operate software, used Skills, Claude Code, and agents to build systems that complete whole tasks, and finally discussed case studies, cost, safety, and model changes. The way people work with Claude changes along the same path: first question and answer, then handing over individual actions, and then handing over an entire task and checking the result.

The larger the task you hand over, the more your own work comes down to three things: stating the goal and constraints clearly, deciding which permissions Claude may use, and checking that the result really meets the requirements. The customer service system in [Section 9.1](09_practical/9.1_customer_service.md) asks for a second confirmation before sensitive operations such as refunds and password changes, and [Section 11.2](11_safety/11.2_guardrail.md) requires human review of high-risk operations such as transfers and file deletion. The reasoning is the same: the model can do the work, but people remain responsible for it.

Models, prices, and interfaces will keep changing, and the specific numbers in this book will go out of date. To check them, start from the official sources listed in [Appendix G](12_appendix/12.7_volatile_facts.md). Your own evaluation set, clear task descriptions, and a system you can roll back will last longer.

I hope this book has taught you more than how to call the Claude API: how to judge which tasks are worth handing to Claude, how far to hand them over, and how to confirm that it got them right.
