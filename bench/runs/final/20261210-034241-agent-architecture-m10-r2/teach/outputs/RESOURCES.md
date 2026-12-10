# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Applied AI team, Sep 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Builders' guide to what goes in the context window, context rot, just-in-time retrieval, notes, compaction and sub-agents. Use for: deciding what an agent keeps in context.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how history accumulates across turns, sizes, compaction. Use for: window sizes and what is sent on each request.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  How notes persist between sessions in storage the application controls. Use for: designing what the assistant saves between visits.
- [Article: "Introducing Contextual Retrieval" (Anthropic, Sep 2024)](https://www.anthropic.com/news/contextual-retrieval)
  Retrieval (RAG), chunks, embeddings, BM25, and when to skip retrieval. Use for: finding the right page in a long manual.

## Wisdom (Communities)

- [LangChain Forum](https://forum.langchain.com/)
  Active forum for people building agent applications, with live threads on memory and retrieval. Tied to LangChain tooling, so use it for ideas, not product choice. Use for: asking how others handle long-term memory and document retrieval.

## Gaps

- No source yet with per-token prices or a worked cost-per-request example.
- No independent (non-Anthropic) source on context rot.
- No guidance on privacy of per-student data kept as memory.
