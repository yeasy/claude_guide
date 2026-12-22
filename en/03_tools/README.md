# Chapter 3: Tools

On its own, Claude only generates text. It cannot look up live information, read private data, or change an external system. Tools fill that gap: you declare the functions that are available, Claude decides when to call them and with what arguments, and your application or Anthropic's hosted environment runs them.

Models sometimes choose the wrong tool or pass bad arguments, and tools time out or fail. This chapter is about making that collaboration dependable. The first four sections cover tool definitions, the call loop, and orchestration. The last three deal with many calls, many tools, and strict output formats.

## Chapter Map

- [3.1 Overview of Tools and How They Work](3.1_overview.md): who runs a tool, the steps in a call, and where cost and risk come from.
- [3.2 Defining Tool Schemas](3.2_schema.md): how to write names, descriptions, and parameters, and how to divide work among tools.
- [3.3 Handling Tool Calls and Returning Results](3.3_results.md): how to handle stop reasons, parallel calls, and failures, with a complete loop.
- [3.4 Agent Orchestration Patterns and Complex Workflows](3.4_orchestration.md): sequential, parallel, routed, and planned execution, plus human approval for high-risk actions.
- [3.5 Programmatic Tool Calling and Code Execution](3.5_programmatic.md): letting Claude call tools in bulk from code, so intermediate results stay out of the context.
- [3.6 Tool Search](3.6_tool_search.md): loading definitions on demand once you have dozens or hundreds of tools.
- [3.7 Structured Outputs](3.7_structured_outputs.md): making final responses and tool arguments conform to a JSON Schema.

The examples require API access. If you use only claude.ai, you can connect tools through [MCP](../04_mcp/README.md).

➡️ [3.1 Overview of Tools and How They Work](3.1_overview.md)
