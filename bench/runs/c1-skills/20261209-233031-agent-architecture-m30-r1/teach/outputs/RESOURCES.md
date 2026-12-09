# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite budget, context rot, compaction, note-taking, just-in-time retrieval, sub-agents. Use for: context and memory design, and sub-agents later.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how history accumulates, usage fields, caching and cost notes. Use for: token and cost reasoning, limits.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Client-side file-based memory, commands, and what the application must handle. Use for: designing notes between sessions.
- [Paper: "Lost in the Middle: How Language Models Use Long Contexts" (Liu et al.)](https://arxiv.org/abs/2307.03172)
  Evidence that accuracy drops for information in the middle of long inputs. Use for: arguing against stuffing the context.

## Wisdom (Communities)

- Local: the senior design team and makerspace staff
  Use for: collecting the real questions students ask, to test retrieval and notes.

## Gaps

- A high-moderation online community for agent builders, with a verified URL.
