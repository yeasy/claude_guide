# Chapter 10 Cost Optimization and Performance Tuning

This chapter explains how to manage costs and tune performance in production.

```mermaid
graph TD
    classDef s1 fill:#E65100,stroke:#333,stroke-width:2px,color:white,font-weight:bold
    classDef s2 fill:#1565C0,stroke:#333,stroke-width:2px,color:white,font-weight:bold
    classDef s3 fill:#2E7D32,stroke:#333,stroke-width:2px,color:white,font-weight:bold
    classDef s4 fill:#7B1FA2,stroke:#333,stroke-width:2px,color:white,font-weight:bold
    classDef center fill:#FFF3E0,stroke:#E65100,stroke-width:3px,color:#333,font-weight:bold

    C["💰 Cost Optimization<br/>Strategies"]:::center
    C --> T["1⃣ Token Pricing<br/>Input/Output<br/>per-token billing"]:::s1
    C --> P["2⃣ Prompt Caching<br/>Cache static context<br/>Lower repeated-input cost"]:::s2
    C --> W["3⃣ Context Window<br/>Manage token budget<br/>Summarize + Trim"]:::s3
    C --> M["4⃣ Model Selection<br/>Haiku < Sonnet < Opus<br/>Right model for task"]:::s4
```

---

## Chapter Highlights

- How token pricing works
- Prompt caching
- Context window management
- Model selection and cost trade-offs

---

## Chapter Navigation

| Section | Topic |
|------|------|
| [10.1](10.1_pricing.md) | How Token Pricing Works |
| [10.2](10.2_caching.md) | Prompt Caching |
| [10.3](10.3_context_mgmt.md) | Context Window Management |
| [10.4](10.4_selection.md) | Model Selection and Cost Trade-Offs |
