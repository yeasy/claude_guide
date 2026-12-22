# Chapter 9: Enterprise Application Case Studies

This chapter uses four illustrative scenarios to show how to connect Claude to business systems. The scenarios differ, but they raise the same question. Model output can be wrong, so which results can be used directly, which must be checked by a program, and which need a person’s approval?

Each section answers that question first and then covers the implementation. The backend controls permissions for any operation that changes business data and ties approvals to specific actions. Code checks numbers and formats. Refusals, truncated output, timeouts, and unknown outcomes never count as success.

## Chapter Map

- [9.1 An AI-Powered Customer Service System](9.1_customer_service.md): combining retrieval with tools, confirming sensitive operations, and handing over to a person.
- [9.2 Document Processing and Knowledge Bases](9.2_doc_processing.md): extracting data from financial documents, validating it in code, citing sources, and routing items for review.
- [9.3 A Data Analysis Assistant](9.3_data_analysis.md): calculating metrics in code, read-only text-to-SQL, and investigating anomalies.
- [9.4 Automated Development Pipelines and Quality Assurance](9.4_qa_test.md): generating tests, checking user interfaces, analyzing failures, and reviewing code in a pipeline.

---

➡️ [9.1 An AI-Powered Customer Service System](9.1_customer_service.md)
