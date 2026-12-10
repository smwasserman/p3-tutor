# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering, 29 Sep 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary engineering article on context as a finite resource, compaction, note-taking and just-in-time retrieval. Use for: what to keep in context and how to manage it.
- [Docs: "Context windows" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official docs on what counts toward the window, how turns accumulate, context rot and overflow. Use for: the context window and what is kept between steps.
- [Docs: "Memory tool" (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Official docs on file-based memory that persists between sessions, run by the application. Use for: notes as memory between sessions, and its security cautions.
- [Article: "Introducing Contextual Retrieval" (Anthropic, 19 Sep 2024)](https://www.anthropic.com/news/contextual-retrieval)
  Explains retrieval (RAG) for knowledge bases too big for the window, with embeddings plus keyword search. Use for: finding the right page in a long manual. Figures are vendor-run tests.
- [Blog: "Managing context on the Claude Developer Platform" (Anthropic, 29 Sep 2025)](https://claude.com/blog/context-management)
  Context editing and memory tool announcement. Use for: clearing stale tool results. Performance figures are vendor-internal.

## Wisdom (Communities)

- [LangChain Forum](https://forum.langchain.com/)
  Active practitioner forum with threads on agent memory and retrieval pipelines. Run by a framework vendor, so it leans toward its tools. Use for: questions on long-term memory and retrieval design.

## Gaps

- No independent (non-vendor) evaluation of memory or context-editing results.
- No sourced per-token price page yet; needed for the cost-per-request budget.
