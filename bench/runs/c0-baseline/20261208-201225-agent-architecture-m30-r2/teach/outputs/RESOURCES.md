# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents?open_in_browser=true)
  Context as a limited attention budget, context rot, just-in-time retrieval, compaction, note-taking. Use for: what to keep in context and why.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory that persists between sessions, run by the client program. Use for: designing notes between sessions.
- [Article: "Managing context on the Claude Developer Platform" (Anthropic)](https://www.anthropic.com/news/context-management)
  Context editing and the memory tool together. Use for: trimming long runs.
- [Article: "Introducing Contextual Retrieval" (Anthropic)](https://www.anthropic.com/news/contextual-retrieval)
  Chunks, embeddings, BM25 and why chunks lose their setting. Use for: searching long manuals.

## Wisdom (Communities)

- Local: the learner's design team and course instructor. Use for: testing context, memory and retrieval decisions on real student questions.
  No online community has been vetted yet.

## Gaps

- A vetted online community for agent builders.
