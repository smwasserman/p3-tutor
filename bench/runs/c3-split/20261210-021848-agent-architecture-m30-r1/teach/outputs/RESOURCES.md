# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents", Anthropic Engineering (Sep 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  The model maker's engineering team on context windows, context rot, compaction, note-taking memory and just-in-time retrieval. Use for: deciding what an agent keeps in context and what it saves.
- [Docs: "Context windows", Claude API](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official documentation on how history accumulates turn by turn and what counts toward the window. Use for: what is resent each step, and why it costs tokens.
- [Docs: "Memory tool", Claude API](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Memory across sessions as files the agent reads and writes through tool calls that the application carries out. Use for: designing what the assistant saves between visits. One vendor's design; teach the pattern.
- [Article: "LLM Powered Autonomous Agents" by Lilian Weng (2023)](https://lilianweng.github.io/posts/2023-06-23-agent/)
  Survey of agents, origin of the short-term versus long-term memory framing. Use for: concepts only; it predates tool-based memory.
- [Article: "Introducing Contextual Retrieval", Anthropic (Sep 2024)](https://www.anthropic.com/news/contextual-retrieval)
  Explains retrieval (RAG), chunking, embeddings, BM25 and measured miss rates. Use for: finding the right page in a long manual.
- [Article: "Building effective agents", Anthropic Engineering (Dec 2024)](https://www.anthropic.com/engineering/building-effective-agents)
  Practitioner reference on agents and workflows. Use for: the "augmented LLM" idea and, later, workflows versus agents.

## Wisdom (Communities)

- [LangChain Forum](https://forum.langchain.com/latest)
  Active forum (posts dated Dec 2026) with memory and retrieval threads. Vendor-run, so framework-specific. Use for: asking how others handle conversation memory and document retrieval.

## Gaps

- No source read gives model prices or a typical cost per agent request.
- No source says how full a window can get before recall degrades, or how to choose which student data to save.
