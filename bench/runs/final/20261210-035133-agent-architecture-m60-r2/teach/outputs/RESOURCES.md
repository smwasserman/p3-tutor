# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Applied AI team, 29 Sep 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  First-party engineering article on finite context, just-in-time retrieval, notes and compaction. Use for: what belongs in context, and how long-running agents stay within it.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official definition of the window, how turns accumulate, context rot and limits. Use for: what counts toward the window and what happens at the limit.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Concrete design of memory across sessions: files kept by your application, read back on demand. Use for: designing per-student memory.
- [Article: "Introducing Contextual Retrieval" (Anthropic)](https://www.anthropic.com/news/contextual-retrieval)
  Explains retrieval (RAG), why chunking loses context, with measured results from Anthropic's own tests. Use for: finding the right page in a long manual.
- [Article: "Building effective agents" (Anthropic)](https://www.anthropic.com/engineering/building-effective-agents)
  Names retrieval, tools and memory as the augmentations of an agent. Use for: workflows versus agents and multi-agent questions in later lessons.

## Wisdom (Communities)

- [LangChain Forum](https://forum.langchain.com/)
  Active, vendor-run forum; threads on long-term memory apply to agents in general. Use for: asking how others handle memory and context in small agent projects.

## Gaps

- Cost per request and how token pricing scales with context in an agent loop.
- Retrieval over long manuals specifically (page-level versus chunk-level).
- A decision rule for what to keep in context versus save between sessions.
- Privacy of per-user memory.
