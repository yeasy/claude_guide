## Chapter Summary

**When you hand a development task to Claude, provide accurate context, set boundaries with permissions and Hooks, and confirm the result with tests and human review. A run that ends normally does not mean the task is done.**

- **Coding assistant (7.1)**: Claude can refactor, debug, and write tests, but it cannot work on code it does not see. Give file locations and constraints, and when the cause of a bug is unclear, find it before changing anything.
- **CLI basics (7.2)**: Put lasting conventions in `CLAUDE.md`, which only guides the model, and write firm limits as permission rules. Terminal sessions start in `auto` mode, where a classifier checks each action but cannot guarantee safety.
- **Agent SDK (7.3)**: After calling the agent, check `is_error`, `subtype`, and `stop_reason`, and verify the output independently. `allowed_tools` only preapproves tools and does not restrict which ones are available.
- **IDE integration (7.4)**: The official extensions let you review diffs and approve plans in the editor. Each tool reads its own rule files, and shared conventions can go in `AGENTS.md`.
- **Case studies (7.5)**: Plan large tasks first, carry them out in steps, and check each step with tests or a comparison.
- **Advanced features (7.6)**: Use worktrees for parallel code changes, and make hooks that serve as safety checks block on failure. The Bash sandbox mainly prevents accidents, so run untrusted code in a container or virtual machine.
- **Cloud scheduled tasks (7.7)**: A schedule, an API call, or a GitHub event can start a task. Nobody is present while it runs, so state what counts as done and limit its repository and connector permissions.
- **Cowork (7.8)**: People who do not write code can use it with files and connected apps. Grant access only to the folders a task needs, and check what it delivers.

A single agent can only do so much. The next chapter covers how to design agent architectures and when several agents should work together.

➡️ [Chapter 8: Agent Architecture Design](../08_agent/README.md)
