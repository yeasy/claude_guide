# Table of Contents

* [Claude Technical Guide](README.md)

## Part I: Foundations

* [Chapter 1: Introducing Claude](01_intro/README.md)
  * [1.1 Anthropic and the Origins of Claude](01_intro/1.1_born.md)
  * [1.2 Overview of the Claude Model Family](01_intro/1.2_model_family.md)
  * [1.3 What Can Claude Do? Six Core Capabilities](01_intro/1.3_capabilities.md)
  * [1.4 Choosing the Right Model: A Decision Framework](01_intro/1.4_model_selection.md)
  * [1.5 Five-Minute Quickstart: The API and Claude Code CLI](01_intro/1.5_quickstart.md)
  * [Chapter Summary](01_intro/summary.md)

* [Chapter 2: Core Prompt Engineering Techniques](02_prompt/README.md)
  * [2.1 Prompting Basics: Best Practices for Claude](02_prompt/2.1_basics.md)
  * [2.2 Structuring Instructions with XML Tags](02_prompt/2.2_xml.md)
  * [2.3 Designing System Prompts](02_prompt/2.3_system_prompt.md)
  * [2.4 Few-Shot Learning](02_prompt/2.4_few_shot.md)
  * [2.5 Chain-of-Thought and Step-by-Step Reasoning](02_prompt/2.5_cot.md)
  * [2.6 Controlling Output Formats](02_prompt/2.6_format.md)
  * [2.7 Prompt Optimization and Debugging: An Engineering Perspective](02_prompt/2.7_optimization.md)
  * [Chapter Summary](02_prompt/summary.md)

## Part II: Tools

* [Chapter 3: Tools](03_tools/README.md)
  * [3.1 Overview of Tools and How They Work](03_tools/3.1_overview.md)
  * [3.2 Defining Tool Schemas](03_tools/3.2_schema.md)
  * [3.3 Handling Tool Calls and Returning Results](03_tools/3.3_results.md)
  * [3.4 Agent Orchestration Patterns and Complex Workflows](03_tools/3.4_orchestration.md)
  * [3.5 Advanced Features: Programmatic Tool Calling and Code Execution](03_tools/3.5_programmatic.md)
  * [3.6 Tool Search: Loading Tools on Demand from Large Libraries](03_tools/3.6_tool_search.md)
  * [3.7 Structured Outputs: Ensuring Consistent Response Formats](03_tools/3.7_structured_outputs.md)
  * [Chapter Summary](03_tools/summary.md)

* [Chapter 4: Model Context Protocol (MCP)](04_mcp/README.md)
  * [4.1 What Is MCP? USB-C for AI](04_mcp/4.1_intro.md)
  * [4.2 MCP Architecture and Core Concepts](04_mcp/4.2_architecture.md)
  * [4.3 A Practical Guide to Configuration and Use](04_mcp/4.3_config.md)
  * [4.4 Practical Scenarios: Combining Multiple MCP Servers](04_mcp/4.4_practice.md)
  * [4.5 Building a Custom MCP Server from Scratch](04_mcp/4.5_custom.md)
  * [Chapter Summary](04_mcp/summary.md)

* [Chapter 5: Computer Use](05_computer_use/README.md)
  * [5.1 Overview of Computer Use Capabilities](05_computer_use/5.1_overview.md)
  * [5.2 How It Works: Screen Capture, Recognition, and Action](05_computer_use/5.2_loop.md)
  * [5.3 Environment Setup and Sandboxing](05_computer_use/5.3_env.md)
  * [5.4 Desktop Automation in Practice](05_computer_use/5.4_practical.md)
  * [5.5 Limitations and Best Practices](05_computer_use/5.5_best_practices.md)
  * [Chapter Summary](05_computer_use/summary.md)

## Part III: Advanced Topics

* [Chapter 6: The Skills System](06_skills/README.md)
  * [6.1 What Are Claude Skills? Adding Specialized Capabilities with Modules](06_skills/6.1_intro.md)
  * [6.2 Structure and Components of Skills](06_skills/6.2_structure.md)
  * [6.3 Using Built-in Skills](06_skills/6.3_builtin.md)
  * [6.4 Creating Custom Skills](06_skills/6.4_custom.md)
  * [6.5 Combining Skills and Using Advanced Techniques](06_skills/6.5_combination.md)
  * [6.6 Debugging and Optimizing Skills](06_skills/6.6_debugging.md)
  * [Chapter Summary](06_skills/summary.md)

* [Chapter 7: Agentic Coding and Claude Code](07_coding/README.md)
  * [7.1 Claude as a Coding Assistant](07_coding/7.1_assistant.md)
  * [7.2 Getting Started with the Claude Code CLI and Basic Administration](07_coding/7.2_cli.md)
  * [7.3 Agent SDK Integration](07_coding/7.3_sdk.md)
  * [7.4 IDE Integration and Workflows](07_coding/7.4_ide.md)
  * [7.5 Autonomous Coding Practices and Case Studies](07_coding/7.5_practical.md)
  * [7.6 Advanced Claude Code Features and the Cross-Platform Ecosystem](07_coding/7.6_advanced.md)
  * [7.7 Cloud Scheduled Tasks: Automating Work with Claude Code](07_coding/7.7_routines.md)
  * [7.8 Cowork: An Agent Tool for Everyone](07_coding/7.8_cowork.md)
  * [Chapter Summary](07_coding/summary.md)

* [Chapter 8: Agent Architecture Design](08_agent/README.md)
  * [8.1 Overview of Claude Agents](08_agent/8.1_intro.md)
  * [8.2 Agent Design Patterns](08_agent/8.2_patterns.md)
  * [8.3 Context Management and Memory](08_agent/8.3_memory.md)
  * [8.4 Extended Thinking: A Mode for Deep Reasoning](08_agent/8.4_extended_thinking.md)
  * [8.5 Multi-Agent Collaboration Patterns and Implementation Frameworks](08_agent/8.5_collaboration.md)
  * [8.6 Agent SDK in Depth: Building Collaborative Multi-Agent Systems](08_agent/8.6_agent_sdk_deep_dive.md)
  * [8.7 Managed Agents: A Fully Managed Agent Platform](08_agent/8.7_managed_agents.md)
  * [Chapter Summary](08_agent/summary.md)

## Part IV: Practical Applications

* [Chapter 9: Enterprise Application Case Studies](09_practical/README.md)
  * [9.1 An AI-Powered Customer Service System](09_practical/9.1_customer_service.md)
  * [9.2 Document Processing and Knowledge Bases](09_practical/9.2_doc_processing.md)
  * [9.3 A Data Analysis Assistant](09_practical/9.3_data_analysis.md)
  * [9.4 Automated Development Pipelines and Quality Assurance](09_practical/9.4_qa_test.md)
  * [Chapter Summary](09_practical/summary.md)

* [Chapter 10: Cost Optimization and Performance Tuning](10_optimization/README.md)
  * [10.1 How Token-Based Billing Works and How to Model Costs](10_optimization/10.1_pricing.md)
  * [10.2 Prompt Caching](10_optimization/10.2_caching.md)
  * [10.3 Context Window Management](10_optimization/10.3_context_mgmt.md)
  * [10.4 Model Selection and Routing Strategies: Routing and Cascading](10_optimization/10.4_selection.md)
  * [Chapter Summary](10_optimization/summary.md)

* [Chapter 11: Safety and Ethics](11_safety/README.md)
  * [11.1 Constitutional AI](11_safety/11.1_cai.md)
  * [11.2 Building Safety Guardrails](11_safety/11.2_guardrail.md)
  * [11.3 Data Privacy and Compliance](11_safety/11.3_privacy.md)
  * [11.4 Responsible AI Applications](11_safety/11.4_responsible.md)
  * [11.5 Adversarial Attacks and Defenses](11_safety/11.5_adversarial.md)
  * [11.6 Enterprise Compliance and Auditing](11_safety/11.6_compliance.md)
  * [Chapter Summary](11_safety/summary.md)

## Part V: Advanced Capabilities

* [Chapter 13: Advanced Capabilities: Emerging Claude Features and Context Engineering](13_advanced/README.md)
  * [13.1 The Claude 5 Family: Current Models and Migration Evaluation](13_advanced/13.1_claude5_preview.md)
  * [13.2 A Practical Guide to Managing Long Conversations](13_advanced/13.2_infinite_chats.md)
  * [13.3 Context Engineering Overview: From Prompt Engineering to Context Engineering](13_advanced/13.3_context_engineering.md)
  * [13.4 Interpreting Model Internals: Progress in Anthropic’s Interpretability Research](13_advanced/13.4_model_interpretability.md)
  * [Chapter Summary](13_advanced/summary.md)

## Appendices

* [Appendices](12_appendix/README.md)
  * [Appendix A: API Reference](12_appendix/12.1_api_ref.md)
  * [Appendix B: Frequently Asked Questions](12_appendix/12.2_faq.md)
  * [Appendix C: Glossary](12_appendix/12.3_glossary.md)
  * [Appendix D: Recommended Resources](12_appendix/12.4_resources.md)
  * [Appendix E: Claude Pricing and Cost Reference](12_appendix/12.5_pricing.md)
  * [Appendix F: Claude vs. Its Competitors—A Comprehensive Selection Guide](12_appendix/12.6_model_comparison.md)
  * [Appendix G: Verification Checklist for Rapidly Changing Facts](12_appendix/12.7_volatile_facts.md)
  * [Appendix H: Claude Version and Migration History](12_appendix/12.8_version_migration.md)

* [Epilogue: From Tool to Partner](EPILOGUE.md)
