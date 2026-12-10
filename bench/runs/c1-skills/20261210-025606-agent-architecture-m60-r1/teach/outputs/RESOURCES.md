# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Attention budget, just-in-time retrieval, compaction, note-taking, sub-agents. Use for: what to keep in context and how to keep it small.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  How the window fills, current sizes, server-side compaction. Use for: current limits (check the live page; sizes change by model).
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/en/docs/agents-and-tools/tool-use/memory-tool)
  File-based memory implemented as a client-side tool. Use for: notes between sessions and storage safety.
- [Article: "Introducing Contextual Retrieval" (Anthropic Engineering)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, embeddings plus keyword search, and adding context to chunks. Use for: finding the right page in long manuals.

## Wisdom (Communities)

- Local: the design-review instructor or teaching assistant for the senior design course
  Use for: critique of where each piece of information lives in the assistant.

## Gaps

- A community for language-model application builders, vetted for moderation, has not been checked yet.
