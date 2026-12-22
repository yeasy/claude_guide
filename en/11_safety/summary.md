## Chapter Summary

**Safety training only lowers risk. Rules that must hold have to be enforced by application code, and a failed check must always block.**

- **Constitutional AI (11.1)**: The principles are written as public text, which the model uses to judge and revise its own responses. This explains why Claude behaves as it does but does not guarantee it every time.
- **Guardrails (11.2)**: Check input, output, and actions separately. Refusals, truncation, and exceptions do not count as a pass, and human approval must be bound to exact arguments.
- **Data and privacy (11.3)**: Data under commercial terms is not used for training by default, but it is retained for a time. Zero data retention covers only some features and models, so check each one.
- **Responsible applications (11.4)**: Test for bias with counterfactuals, tell users they are dealing with AI, and have a qualified person review decisions that affect people's rights.
- **Adversarial attacks (11.5)**: Assume that an injection will eventually succeed, and contain the damage by limiting permissions and outbound channels.
- **Compliance and auditing (11.6)**: Do not send identifying information you do not need. Pseudonymized data is still personal data. Logs must show who approved what.

The next chapter covers the new capabilities of current models, along with managing long conversations and context.

➡️ [Chapter 13: Advanced Capabilities: Emerging Claude Features and Context Engineering](../13_advanced/README.md)
