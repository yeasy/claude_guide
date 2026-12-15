## Chapter Summary

A structured prompt defines the task, supplies the necessary context, and specifies how to present the result.

### Review of Key Concepts

#### Basic Principles: Clear, Direct, Specific

Every advanced technique builds on clear communication.
*   **Eliminate ambiguity**. State your intent explicitly.
*   **Use affirmative instructions**: State what to do rather than what to avoid.
*   **Provide specific context**: Explain the background as you would when assigning a task to a new employee.

#### Structured Thinking

*   **Explicit separation**: Use `<tag>` to separate instructions from data.
*   **Semantic anchors**: XML tags are the structural cues Claude knows best.
*   **Robustness**: As the context grows longer, structure becomes essential to keeping model output under control.

#### System Prompts

*   A system prompt sets the AI's defaults.
*   It specifies the **role**, **scope of knowledge**, and **tone**.
*   It has the highest instruction priority and helps prevent the model from forgetting instructions or succumbing to prompt injection attacks.

#### Guidance and Control Techniques

*   **Few-shot prompting**: Let the AI imitate the format and style of examples without lengthy explanations.
*   **Chain of thought**: Use `<thinking>` to ask the AI to reason before answering complex logic questions.
*   **Structured Outputs**: For newer models, prefer API-level constraints on output structure. Prefill is available only on older models that still support it.

#### Engineering Through Iteration

*   Improve prompt quality through repeated **testing**.
*   Build a **golden dataset** of real-world cases.
*   Use **metaprompting** to have AI help you write prompts for AI.

### Developer Checklist

Before deploying a prompt to production, check each item:
- [ ] **Is the structure clear?** Have you used XML to distinguish the different sections?
- [ ] **Are there examples?** Have you provided at least one few-shot example?
- [ ] **Does it guard against prompt injection?** Is user input enclosed in `<user_input>` tags?
- [ ] **Does it support reasoning?** Have you enabled CoT for complex reasoning tasks?
- [ ] **Is the format correct?** Have you used Structured Outputs, strict tool inputs, or constraints that ensure the output can be parsed?

### Next Chapter

Once you master prompt engineering, you can get Claude to produce high-quality text, but it can still only “talk.”
The next chapter explains how to connect it to APIs, databases, and external systems.

➡️ [Chapter 3: Tool Use](../03_tools/README.md)

---

> 📝 **Found an error or have a suggestion for improvement?** Please open an [issue](https://github.com/yeasy/claude_guide/issues) or submit a [PR](https://github.com/yeasy/claude_guide/pulls).
