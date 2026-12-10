# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context rot, just-in-time retrieval, compaction, note-taking, sub-agents. Use for: what to keep in context and how to keep it small.
- [Docs: Context windows (Claude Developer Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window and how it grows across tool-use turns. Use for: cost and limit questions.
- [Docs: Memory tool (Claude Developer Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A client-side file-based memory, with security notes. Use for: designing memory between sessions.
- [Paper: "Lost in the Middle: How Language Models Use Long Contexts" (Liu et al., TACL 2024)](https://aclanthology.org/2024.tacl-1.9/)
  Models use facts in the middle of long inputs less well. Use for: arguing against stuffing context.

## Wisdom (Communities)

- Local: the makerspace instructors and the design team's review panel
  Use for: testing which student facts must never be forgotten or stale.

## Gaps

- No trusted online community found yet for agent design questions; revisit.
