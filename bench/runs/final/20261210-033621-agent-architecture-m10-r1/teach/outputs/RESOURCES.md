# Agent Architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Applied AI team, Sep 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, just-in-time retrieval, compaction, note-taking. Use for: deciding what stays in an agent's context and what is kept outside it.
- [Docs: Memory tool (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  How notes persist between sessions as files your own application stores. Use for: designing what the assistant saves between visits, and its privacy and size limits.
- [Article: "Managing context on the Claude Developer Platform" (Anthropic, Sep 2025)](https://claude.com/blog/context-management)
  Context editing and the memory tool, with Anthropic's own evaluation figures. Use for: clearing stale tool results.
- [Article: "Introducing Contextual Retrieval" (Anthropic, Sep 2024)](https://www.anthropic.com/news/contextual-retrieval)
  What retrieval (RAG) is and when a knowledge base needs it. Use for: finding the right page in a long manual.
- [Article: "Building effective agents" (Anthropic, Dec 2024)](https://www.anthropic.com/engineering/building-effective-agents)
  Retrieval, tools and memory as the building blocks, plus workflows versus agents. Use for: concepts only; some tooling has since changed.

## Wisdom (Communities)

- [LangChain Forum](https://forum.langchain.com/)
  Active forum with threads on agent memory and tool use. Use for: asking how others handle long-term memory; expect LangChain-specific talk.

## Gaps

- A source on how the full message history is resent on every model call, and how billed input tokens grow with it.
- Guidance on chunk size for long manuals.
