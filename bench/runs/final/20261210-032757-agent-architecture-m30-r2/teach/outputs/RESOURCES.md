# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents", Anthropic Engineering (29 Sep 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, retrieval, compaction, notes outside the window, sub-agents. Use for: what to keep in context and what to move out.
- [Docs: "Context windows", Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how turns accumulate, context rot, compaction. Use for: exact mechanics of the window.
- [Docs: "Memory tool", Claude Platform Docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Memory between sessions as files the application stores. Use for: designing what the assistant saves per student.
- [Article: "Introducing Contextual Retrieval", Anthropic (19 Sep 2024)](https://www.anthropic.com/news/contextual-retrieval)
  Plain definition of retrieval (RAG), chunking, and why chunks lose context. Use for: finding the right page in a long manual.
- [Article: "Building effective agents", Anthropic (19 Dec 2024)](https://www.anthropic.com/engineering/building-effective-agents)
  The augmented model (retrieval, tools, memory), workflows versus agents. Use for: overall architecture choices.

## Wisdom (Communities)

- [Hacker News thread on "Effective context engineering for AI agents"](https://news.ycombinator.com/item?id=45418251)
  One thread of practitioners debating context rot and evals; not an ongoing community. Use for: seeing critiques of the ideas.

## Gaps

- Cost per call and how cost grows as history is resent (no pricing source read yet).
- Retrieval specific to long manuals (page or section-aware chunking).
- An active, dedicated community on agent memory.
