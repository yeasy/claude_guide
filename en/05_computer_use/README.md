# Chapter 5: Computer Use

Computer use lets Claude see the screen through screenshots and request mouse and keyboard actions, so it can work with software that has no API. Your program performs the actions. Claude only requests them, which means that isolation, approval, and stopping conditions are yours to implement.

It is slower than an API and makes more mistakes. This chapter addresses three questions: which tasks suit it, how to implement the loop of screenshots and actions correctly, and how to keep the damage from wrong actions and prompt injection within acceptable limits.

## Chapter Map

- [5.1 Overview](5.1_overview.md): Comparison with APIs, browser tools, and RPA, along with use cases and main risks
- [5.2 How It Works](5.2_loop.md): The members of the toolset, batch actions and failure handling, coordinate scaling, and token costs
- [5.3 Environment and Sandboxing](5.3_env.md): Running the official demo container, limiting network access and permissions, and diagnosing black screens and missed clicks
- [5.4 Desktop Automation in Practice](5.4_practical.md): Form entry, interface checks, and a multi-application task
- [5.5 Limitations and Best Practices](5.5_best_practices.md): Known limitations, prompt writing, hybrid architectures, and screenshot privacy

---

➡️ [5.1 Overview of Computer Use Capabilities](5.1_overview.md)
