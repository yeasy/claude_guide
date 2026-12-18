# Chapter 2: Core Prompt Engineering Techniques

[Prompt engineering](https://baohua.ai/books/prompt_engineering_guide/en/) is the practice of designing instructions and examples that help Claude produce useful results. Small changes to a prompt can have a substantial effect on quality.

> **Prompt engineering and context engineering**. This chapter focuses on **a single interaction**. It covers wording, structure, examples, and reasoning. [Section 13.3](../13_advanced/13.3_context_engineering.md) examines how the **application** selects and organizes the information the model receives, including retrieval-augmented generation (RAG) results, tool outputs, and conversation history. Prompt engineering addresses how to phrase a request. Context engineering determines what information to supply.

---

## Why Does Prompt Engineering Matter?

The same model can produce vastly different results depending on the prompt:

```text
❌ Poor prompt
"Write some code for me."

✅ Good prompt
"Write a Python function that calculates the nth term of the Fibonacci sequence.
Requirements:
1. Use recursion.
2. Add caching to improve performance.
3. Include type annotations.
4. Write a docstring explaining how to use the function."
```

Prompt engineering is a set of techniques you can learn and reuse. There's no guesswork involved.

---

## Learning Objectives

By the end of this chapter, you should be able to:

- [ ] Write clear, direct, specific prompts
- [ ] Structure complex instructions with XML tags
- [ ] Design high-quality system prompts
- [ ] Apply few-shot learning to improve output quality
- [ ] Use chain-of-thought prompting to guide Claude through step-by-step reasoning
- [ ] Control the output format precisely
- [ ] Debug and refine prompts that produce poor results

---

## Chapter Guide

| Section | Topic | Core Techniques |
|------|------|---------|
| [2.1](2.1_basics.md) | Basic Principles | Clarity, directness, specificity |
| [2.2](2.2_xml.md) | XML Tags | Structuring complex instructions |
| [2.3](2.3_system_prompt.md) | System Prompts | Defining roles and setting behavioral constraints |
| [2.4](2.4_few_shot.md) | Few-Shot Learning | Guiding output with examples |
| [2.5](2.5_cot.md) | Chain of Thought and Step-by-Step Reasoning | Step-by-step reasoning and deeper thinking |
| [2.6](2.6_format.md) | Output Control | Format, length, style |
| [2.7](2.7_optimization.md) | Debugging and Optimization | Common problems and solutions |

---

## Core Principle

The central principle of communicating with Claude is simple:

> **Give Claude the background you would give a capable new colleague.**

Tell Claude:
1. **Who you are** (context)
2. **What you need** (task)
3. **What counts as a good result** (criteria)
4. **What limits apply** (constraints)

---

## The ROI of Prompt Engineering

Here's how time spent on prompt engineering pays off:

| Investment | Return |
|------|------|
| 10 minutes learning to structure prompts | Avoid hours of back-and-forth revisions |
| 5 minutes thinking through example design | Significantly improve the quality of the first response |
| 1 round of system prompt optimization | Benefit the entire project over time |

---

> 💡 **Practice tip**. Test the examples in each section at [claude.ai](https://claude.ai) or through the API.
