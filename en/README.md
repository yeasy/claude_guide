# Claude Technical Guide

A practical guide to prompting Claude, working with the API and Claude Code, and building agents.

**[Read online](https://baohua.ai/books/claude_guide/en/)** · [Chinese edition](https://baohua.ai/books/claude_guide/) · [GitBook (Chinese)](https://yeasy.gitbook.io/claude_guide/di-yi-bu-fen-ji-chu-pian/01_intro)

[Contents on GitHub](https://github.com/yeasy/claude_guide/blob/main/en/SUMMARY.md) · [Download PDF](https://github.com/yeasy/claude_guide/releases/download/preview-pdf/claude_guide-en.pdf)

<img src="cover.png" width="210" alt="Claude Technical Guide cover">

## About This Book

This book helps developers, product owners, automation engineers, and enterprise architects decide when to use Claude and which interface to choose. It explains how to combine the API, Claude Code, the Agent SDK, MCP, Skills, and Computer Use with the security controls a production system needs.

> This guide focuses on Claude’s capabilities, API limits, product choices, migration strategies, and readiness for production. It refers to separate guides on prompting, context engineering, agent design, and harness engineering where relevant. Model IDs, prices, context windows, and feature availability change frequently. Check the official model and pricing pages and the relevant product documentation before deployment.

The book covers the core capabilities of the Claude Fable, Opus, Sonnet, and Haiku families. Consult the official model page for deprecation status as well.

## Where to Start

- **Everyday use** · Start a conversation at [claude.ai](https://claude.ai). Then use [Prompting Basics](02_prompt/2.1_basics.md) and the [XML Tag Examples](02_prompt/2.2_xml.md) to rewrite the prompt for the same task. Compare the two responses.
- **Integrating the Claude API** · Use the [API Reference](12_appendix/12.1_api_ref.md) to send your first message. Then read [Calling Tools and Returning Results](03_tools/3.3_results.md) to learn how an application runs tools and returns the results to the model. As you follow along, use the [SDK versions pinned for the examples](https://github.com/yeasy/claude_guide/blob/main/examples/requirements.txt) and verify that your account has access to the model used in the [minimal example](https://github.com/yeasy/claude_guide/blob/main/examples/messages_api.py).
- **Developing with Claude Code** · Start with [Getting Started with the Claude Code CLI](07_coding/7.2_cli.md). Practice reading code, reviewing changes, and setting permissions in a familiar project. For programmatic integration, continue with [Agent SDK Integration](07_coding/7.3_sdk.md).

<details>

<summary>Reading paths by role and prerequisites</summary>

If you're new to Claude, spend five minutes trying a conversation (2 minutes), rewriting a prompt (2 minutes), and learning [how tool use works](03_tools/3.1_overview.md) (1 minute). General users can continue with Chapters 1–3 to learn about model selection, everyday conversations, and tool use.

- **AI application developers and automation engineers** · Read Chapters 1–2 first. Then work through Chapters 3–8 with the API reference in Appendix A. Finally, use Chapters 9–11 and Appendix G to review case studies, costs, and security requirements.
- **Product owners, business professionals, and enterprise architects** · Start with Chapter 1 to understand Claude's capabilities and limitations. Read selected sections of Chapters 8–11 to plan your application. Then consult Chapter 13 and Appendixes A, F, and G to verify the interfaces and capabilities your design relies on.
- **Prompt engineers** · Read Chapters 1–2 and Sections 3.1–3.3. Then use the examples in Chapters 4–6 to practice structuring prompts, calling tools, and designing multimodal tasks.
- **AI research enthusiasts** · Start with Chapter 1 to learn how the models have evolved. Then read [Interpreting Model Internals](13_advanced/13.4_model_interpretability.md).

For everyday use, you need basic computer skills and access to Claude. Familiarity with the fundamentals of large language models helps. Before starting the API exercises, you should know Python or JavaScript, HTTP, and JSON. The MCP and Computer Use exercises require familiarity with the command line, package management, and container tools such as Docker. The Claude Code exercises require familiarity with Git, the terminal, and the scope of project permissions.

</details>

<details>

<summary>Runnable examples and offline tests</summary>

The repository includes three minimal examples you can test offline. They read credentials only during live runs.

- [Minimal Messages API Call](https://github.com/yeasy/claude_guide/blob/main/examples/messages_api.py)
- [Complete Client-Side Tool Loop](https://github.com/yeasy/claude_guide/blob/main/examples/tool_use_loop.py)
- [Handling Success and Failure Events in the Agent SDK](https://github.com/yeasy/claude_guide/blob/main/examples/agent_sdk_minimal.py)

Once you install the dependencies pinned in [`examples/requirements.txt`](https://github.com/yeasy/claude_guide/blob/main/examples/requirements.txt), you can run the tests offline without an API key.

```bash
python3 -m venv .venv && . .venv/bin/activate
python3 -m pip install -r examples/requirements.txt
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

Before running `messages_api.py` against the live API, set `ANTHROPIC_API_KEY` as described in the Anthropic SDK documentation. The Agent SDK example uses the SDK's supported authentication mechanisms for Claude Code or the API. Keep credentials out of the repository.

</details>

## Book Structure

- **Fundamentals (Chapters 1–2)** · [Claude Overview and Model Selection](01_intro/README.md) and [Prompt Engineering](02_prompt/README.md).
- **Tools (Chapters 3–5)** · [Tool Use](03_tools/README.md), [MCP](04_mcp/README.md), and [Computer Use](05_computer_use/README.md).
- **Advanced Topics (Chapters 6–8)** · [Skills](06_skills/README.md), [Claude Code](07_coding/README.md), and [Agent Architecture Design](08_agent/README.md).
- **Putting Claude into Practice (Chapters 9–11)** · [Enterprise Case Studies](09_practical/README.md), [Cost and Performance](10_optimization/README.md), and [Safety and Ethics](11_safety/README.md).
- **Advanced Capabilities (Chapter 13)** · [Emerging Claude Features, Context Engineering, and Model Interpretability](13_advanced/README.md).
- **[Appendixes](12_appendix/README.md)** · API reference, frequently asked questions, glossary, resources, pricing, competitor comparisons, and a [Checklist for Verifying Frequently Changing Facts](12_appendix/12.7_volatile_facts.md).

## Further Reading

- [Prompt Engineering Guide](https://baohua.ai/books/prompt_engineering_guide/en/) · Learn general prompting principles and practices.
- [Context Engineering Guide](https://baohua.ai/books/context_engineering_guide/en/) · Move from prompt design to managing context in production.
- [Harness Engineering Guide](https://baohua.ai/books/harness_engineering_guide/en/) · Understand the runtime infrastructure behind agents such as Claude Code.
- [Software Engineering in the Age of AI](https://baohua.ai/books/ai_software_engineering_guide/en/) · Deliver reliable software with coding agents such as Claude Code.

<details>

<summary>More books in the series</summary>

- [AI for Beginners](https://baohua.ai/books/ai_beginner_guide/en/) · Start with the fundamentals.
- [Agentic AI Guide](https://baohua.ai/books/agentic_ai_guide/en/) · Explore agent architecture, multiagent collaboration, and AgentOps in depth.
- [AI Security Guide](https://baohua.ai/books/ai_security_guide/en/) · Learn about attacks, defenses, and governance in language model security.
- [OpenClaw Guide](https://baohua.ai/books/openclaw_guide/en/) · Learn how to use an open-source agent framework and how it works.
- [LLM Internals](https://baohua.ai/books/llm_internals/en/) · Understand the principles and architecture underlying large language models.

</details>

## Contributions and Feedback

Report errors or broken links in [GitHub Issues](https://github.com/yeasy/claude_guide/issues), or [submit a pull request](https://github.com/yeasy/claude_guide/pulls) to revise the text or add case studies.

<details>

<summary>Local development and preview</summary>

After installing [mdPress](https://github.com/yeasy/mdpress), start the local preview from the repository root and open `http://localhost:9000`.

```bash
brew install --cask yeasy/tap/mdpress-cli
mdpress-cli serve
```

The [preview PDF for the default branch](https://github.com/yeasy/claude_guide/releases/download/preview-pdf/claude_guide-en.pdf) updates as changes land on the main branch. See the Releases page for official editions.

</details>

## License

This book is licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
