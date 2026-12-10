# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Applied AI team, Sep 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite budget, compaction, note-taking memory, just-in-time retrieval, sub-agents. Use for: deciding what an agent keeps in context.
- [Docs: Context windows (Claude Developer Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how it accumulates, context rot, limits. Use for: exact rules and current window sizes.
- [Docs: Memory tool (Claude Developer Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory that the application stores, commands, security cautions. Use for: designing what is saved between sessions.
- [Article: "Introducing Contextual Retrieval" (Anthropic, Sep 2024)](https://www.anthropic.com/engineering/contextual-retrieval)
  RAG steps, embeddings vs BM25, chunk context, reranking, with measured figures. Use for: finding the right page in a long manual.

## Wisdom (Communities)

No community verified yet; r/LLMDevs could not be opened by the fetch tool.

## Gaps

- A checked, active community for people building agents.
