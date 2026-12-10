# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents", Anthropic Engineering, 29 Sep 2025](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, retrieval at run time, notes, compaction and sub-agents in one article. Use for: what to keep in context, what to move out of it.
- [Docs: "Context windows", Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how turns accumulate, context rot. Use for: the window's mechanics and limits.
- [Docs: "Memory tool", Claude Platform Docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Memory across sessions as files the application stores and the model reads on demand. Use for: designing what the assistant saves between visits, and the safeguards.
- [Article: "Introducing Contextual Retrieval", Anthropic Engineering, 19 Sep 2024](https://www.anthropic.com/news/contextual-retrieval)
  Why and how retrieval works: chunks, embeddings, BM25, and when a knowledge base is small enough to skip it. Use for: finding the right page in a long manual.
- [Blog: "Managing context on the Claude Developer Platform", Anthropic, 29 Sep 2025](https://claude.com/blog/context-management)
  Context editing plus the memory tool; figures are from internal evaluations. Use for: keeping long loops cheap.

## Wisdom (Communities)

- [Hugging Face Forums](https://discuss.huggingface.co/)
  General ML forum with active agent and RAG threads. Use for: asking how others chunk and search documents like manuals.

## Gaps

- No independent (non-vendor) source on context and memory yet.
- Nothing on chunking equipment manuals (tables, diagrams, part numbers) specifically.
- No cost arithmetic or pricing source for re-sent history.
