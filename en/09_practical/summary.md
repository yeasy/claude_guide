## Chapter Summary

**Before connecting Claude to a business system, decide which results can be used directly, which a program must check, and which a person must approve. Failures and unknown outcomes must never count as success.**

- **Customer service (9.1)**: User identity comes from the login session. For operations such as refunds, the user confirms the specific action and the backend checks it again. Hand over when the user asks for a person, the request exceeds the agent’s authority, or the conversation is stuck, and pass on the tool records and the full conversation.
- **Document processing (9.2)**: Claude extracts the data, and code checks that it reconciles. Route documents by validation results and business rules, not by the model’s own confidence score. Citations show where a statement comes from but do not prove that it is right.
- **Data analysis (9.3)**: Calculate in code and SQL, and define the metric first. Database permissions enforce read-only access, and user input is passed as parameters. A query that runs without errors may still use the wrong definition.
- **Development pipelines (9.4)**: Check the expected values in generated tests against the requirements. The model’s review does not replace tests or human approval, and an unfinished review must be shown as such.

The next chapter covers how to control cost and latency.

➡️ [Chapter 10: Cost Optimization and Performance Tuning](../10_optimization/README.md)
