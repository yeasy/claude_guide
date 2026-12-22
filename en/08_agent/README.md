# Chapter 8: Agent Architecture Design

When the steps of a task can be written down in advance, code is enough to orchestrate them. Only when the steps cannot be predicted does it make sense to let the model decide what to do next. An agent does the latter: in a loop, the model calls tools, reads the results, and decides whether to continue, until the task is done or a limit is reached.

More autonomy costs more and makes mistakes more damaging. This chapter starts with design patterns, memory, and thinking for a single agent, then covers how several agents divide work. It ends with two ways to run agents: on your own infrastructure with the Agent SDK, or as a hosted service with Managed Agents.

## Chapter Navigation

- [8.1 Overview of Claude Agents](8.1_intro.md): how agents differ from chatbots and workflows, and what to consider before building one
- [8.2 Agent Design Patterns](8.2_patterns.md): ReAct, planning before execution, reflection, routing, and harnesses for long tasks
- [8.3 Context Management and Memory](8.3_memory.md): what stays in context, what is stored outside, and how to access it safely
- [8.4 Extended Thinking](8.4_extended_thinking.md): thinking modes by model, rules for returning thinking blocks, and cost
- [8.5 Multi-Agent Collaboration](8.5_collaboration.md): collaboration patterns, message contracts, a LangGraph example, and Claude Code subagents
- [8.6 Agent SDK in Depth](8.6_agent_sdk_deep_dive.md): a testable contract review program covering permissions, retries, cost, and batch recovery
- [8.7 Managed Agents](8.7_managed_agents.md): what the hosted runtime offers, where it stops, and when to choose it

➡️ [8.1 Overview of Claude Agents](8.1_intro.md)
