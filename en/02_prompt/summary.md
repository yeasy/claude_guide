## Chapter Summary

**A good prompt leaves the model nothing to guess: it states the goal, material, constraints, and definition of done, and every change to it is checked against an evaluation set.**

- **Basics (2.1)**: Remove ambiguity, give reasons for constraints, and say what to do.
- **XML tags (2.2)**: Separate instructions, material, and user input. Put long material first and requirements last. Tags are not a security boundary.
- **System prompts (2.3)**: Set the role, scope, and rules for the whole conversation, and don't change them once it starts. Enforce hard limits in code.
- **Few-shot (2.4)**: Start with 3 to 5 examples that resemble real input and cover edge cases. Let evaluation decide whether to add more.
- **Chain of thought (2.5)**: Thinking is built into current models. Guide it with `effort` and clear criteria, and don't ask the model to write its reasoning in the reply.
- **Output control (2.6)**: Use structured outputs for data that programs parse. Control length with explicit requirements, not by truncating with `max_tokens`.
- **Optimization and debugging (2.7)**: Collect samples from real failures, change one thing at a time, and compare results before and after.

A prompt determines how the model understands a task. To retrieve outside information and take actions, it also needs tools.

➡️ [Chapter 3: Tools](../03_tools/README.md)
