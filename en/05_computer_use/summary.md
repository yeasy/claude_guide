## Chapter Summary

**Computer use lets Claude operate software that has no API. It is slow, makes mistakes, and can be misled by what is on the screen, so use it only for steps that must go through a graphical interface, and have your program handle isolation, approval, and verification.**

- **Overview (5.1)**: Claude requests mouse and keyboard actions based on screenshots and can cope with interface changes. Use an API or MCP server first if there is one, and consider browser tools for web-only tasks.
- **How it works (5.2)**: Your application performs the actions. A batch runs in order and stops at the first failure, and every call needs a result. Coordinates are in screenshot pixels and must be converted if the screenshot was scaled.
- **Environment (5.3)**: Run in a dedicated container or virtual machine, don’t mount host credentials, and limit the reachable domains and the user’s permissions.
- **Examples (5.4)**: Let the program split the task and verify the results independently. Approve submissions against a screenshot, and keep browsing untrusted pages separate from using signed-in accounts.
- **Limitations and practices (5.5)**: Claude may make a mistake without noticing. Ask for checks in the prompt, and cap turns and cost in the program.

Being able to operate an interface isn’t the same as knowing how work is done in a particular field. The next chapter covers how to supply that knowledge with Skills.

➡️ [Chapter 6: The Skills System](../06_skills/README.md)
