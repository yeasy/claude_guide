## Chapter Summary

**Orchestrate tasks with code when the steps can be written down, and use an agent only when they cannot be predicted. Either way, set acceptance criteria, permission boundaries, and stopping conditions.**

- **Agents and workflows (8.1)**: Workflows follow predefined code paths; in an agent, the model decides the next step. Start with the simplest solution and add autonomy only when needed.
- **Design patterns (8.2)**: Use ReAct when the environment is uncertain, and plan first when the steps are fairly stable. Reflection needs tests or criteria to work from. Long tasks carry over between sessions through a feature list, a progress log, and end-to-end tests.
- **Context and memory (8.3)**: Keep only what is needed now in the window, store the rest outside, and fetch it on demand. With the memory tool, the application must validate every path.
- **Extended thinking (8.4)**: Current models decide when to think, and `effort` adjusts how much. When you return tool results, send thinking blocks back unchanged.
- **Multi-agent collaboration (8.5)**: Split a task only when subtasks are independent and the information exceeds one window. Hand off work through a structured contract, and limit the number of revisions.
- **Agent SDK (8.6)**: The end of the message stream does not mean success. The application must decide whether a result is usable, whether a retry is safe, and whether spending is over the limit.
- **Managed Agents (8.7)**: The default hosted option removes the work of running the loop and sandboxes. The API is still in beta, though, and session records are stored at Anthropic, so it does not suit workloads that require zero data retention or HIPAA coverage.

The next chapter uses several enterprise scenarios to show how these practices fit together.

➡️ [Chapter 9: Enterprise Application Case Studies](../09_practical/README.md)
