# Chapter 2: Core Prompt Engineering Techniques

A model can work only from what it is given. Anthropic's documentation suggests treating Claude as a brilliant new employee who doesn't know your norms and workflows. Anything you leave out about the goal, background, material, constraints, or definition of done, it has to guess. This chapter covers how to state a task so that no guessing is needed, and how to test whether a change to a prompt helps.

Deciding which material to give the model in a long task is context engineering; see [13.3](../13_advanced/13.3_context_engineering.md). For general methods that are not specific to Claude, see the [*Prompt Engineering Guide*](https://baohua.ai/books/prompt_engineering_guide/en/).

## Chapter Map

- [2.1 Prompting Basics](2.1_basics.md): state the goal, constraints, and definition of done.
- [2.2 XML Tags](2.2_xml.md): separate instructions, material, and examples.
- [2.3 System Prompts](2.3_system_prompt.md): set the role, scope, and rules for a whole conversation.
- [2.4 Few-Shot Learning](2.4_few_shot.md): use examples to show formats and criteria that are hard to describe.
- [2.5 Chain of Thought](2.5_cot.md): guide reasoning on models whose thinking is always on.
- [2.6 Output Format Control](2.6_format.md): get results that programs can parse and that are the right length.
- [2.7 Optimization and Debugging](2.7_optimization.md): build an evaluation set and revise prompts based on failures.

---

➡️ [2.1 Prompting Basics: Best Practices for Claude](2.1_basics.md)
