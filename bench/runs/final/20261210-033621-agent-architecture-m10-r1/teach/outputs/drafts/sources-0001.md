# Sources for O3: context and memory in an agent

Learner context: Riley, Python-comfortable, has never called a model from code; knows the agent loop (record 0002) but not tokens or the context window. Makerspace assistant must answer from long machine manuals and remember each student's training status between visits. Budget is small.

## Sources
1. **PRIMARY.** "Effective context engineering for AI agents", Anthropic Applied AI team (Prithvi Rajasekaran, Ethan Dixon, Carly Ryan, Jeremy Hadfield), 29 Sep 2025. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents . Trustworthy: first-party engineering article from a model maker; covers window, rot, retrieval, compaction, notes in one place. Opened and read.
2. "Memory tool", Claude Platform Docs, Anthropic. https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool . Official docs; shows concretely how notes persist between sessions (client-side files). Opened and read.
3. "Managing context on the Claude Developer Platform" (context editing and memory tool announcement), Anthropic, 29 Sep 2025. https://claude.com/blog/context-management (the anthropic.com/news/context-management URL redirects here). Official; the only source of the 39% / 84% figures. Opened and read.
4. "Introducing Contextual Retrieval", Daniel Ford, Anthropic Engineering, 19 Sep 2024. https://www.anthropic.com/news/contextual-retrieval . Official; explains RAG and when it is needed. Opened and read.
5. "Building effective agents", Erik S. and Barry Zhang, Anthropic, 19 Dec 2024. https://www.anthropic.com/engineering/building-effective-agents . Official; names retrieval, tools and memory as the augmentations of the basic building block. Note: the page itself says much of the tooling described has changed since Dec 2024 (seen in search snippet; I did not verify the banner in the fetched page), so use it for concepts only. Opened and read.

## Claims
Quotes are as returned by the page fetch; some fetches returned only paraphrase for long sentences, marked "paraphrase, no exact quote".

1. Context is the set of tokens given to the model when it generates; it is finite. (S1) "Context refers to the set of tokens included when sampling from a large-language model (LLM)." and "Context, therefore, must be treated as a finite resource with diminishing marginal returns."
2. Longer context makes recall worse ("context rot"); every token spends an attention budget. (S1) "Every new token introduced depletes this budget by some amount." Paraphrase, no exact quote: recall of information in context gets worse as token count grows.
3. Goal is the smallest set of high-signal tokens that makes the desired outcome likely. (S1) Paraphrase, no exact quote.
4. What is kept between steps: within one run the context accumulates (the loop's messages and tool results), and agents get "ground truth" from the environment each step. (S5) "it's crucial for the agents to gain "ground truth" from the environment at each step". Note: the claim that the context grows each step is my inference from the loop, not a quote; S3 supports it indirectly (stale tool results pile up and are cleared).
5. Tool results can go stale and be cleared to save space (context editing). (S3) "Context editing automatically clears stale tool calls and results from within the context window".
6. Compaction: summarize a conversation near the limit and start a new window with the summary. (S1) Paraphrase, no exact quote. Docs: "Compaction automatically summarizes the whole conversation on the server when the conversation approaches the context window limit." (S2) Memory "preserves the information that must survive summarization." (S2)
7. Between sessions the model does not remember by itself; memory is something the application stores and reloads. (S2) "Claude requests file operations, and your application runs them." and "Memory lives entirely in your application." Also "files that persist between sessions". Caveat on the "does not remember by itself" wording: it is my framing; the docs only say memory lives in the application.
8. Notes as memory (structured note-taking): the agent writes notes outside the window and pulls them back later. (S1) "the agent regularly writes notes persisted to memory outside of the context window." and "These notes get pulled back into the context window at later times." (S2) "Claude can create, read, update, and delete files that persist between sessions, building up knowledge over time without keeping everything in the context window."
9. Just-in-time retrieval: keep lightweight references (file paths, stored queries, links) and load data with tools at run time instead of loading everything up front. (S1) "maintain lightweight identifiers (file paths, stored queries, web links, etc.)". (S2) "Rather than loading all relevant information up front, an agent records what it learns in memory files and reads them back on demand."
10. Retrieval (RAG) finds relevant pieces of a large knowledge base and adds them to the prompt. (S4) "RAG is a method that retrieves relevant information from a knowledge base and appends it to the user's prompt". When the base is too big: "For larger knowledge bases that don't fit within the context window, RAG is the typical solution." Small base: under 200,000 tokens (about 500 pages) can go in the prompt whole.
11. An agent's basic unit is an LLM with retrieval, tools and memory. (S5) "The basic building block of agentic systems is an LLM enhanced with augmentations such as retrieval, tools, and memory." Also: "optimizing single LLM calls with retrieval and in-context examples is usually enough."
12. Memory needs care: security and hygiene. (S2) Restrict to `/memories` and guard against path traversal; cap file size; expire old files; "Claude usually refuses to write sensitive information to memory files" but the docs advise adding validation. Relevant to storing student training status (privacy).
13. Multisession pattern: a progress log written at the end of a session and read at the start of the next. (S2) "Each new session opens by reading those memory files."

### Attribution
- "Context rot" and "context engineering" are used by the Anthropic Applied AI team in S1. S1 describes context rot as seen in needle-in-a-haystack benchmarks; I did not read the benchmark papers, so do not say Anthropic coined the term. Say "Anthropic's article uses the term".
- "Contextual Retrieval" is Anthropic's named technique (S4, Daniel Ford). "RAG" is a general method; S4 does not credit its origin and neither should the lesson.
- "Structured note-taking" and "agentic memory" are S1's names. The memory tool is Anthropic's product, a client-side file tool; the lesson should present it as one example of the pattern, not the only way (MISSION excludes comparing companies).

### Caveats
- S1: just-in-time retrieval has a cost. "Of course, there's a trade-off: runtime exploration is slower than retrieving pre-computed data." A hybrid (some data loaded up front, some fetched) "might be better suited for contexts with less dynamic content, such as legal or finance work." Also agents without guidance can waste context.
- S4: the 200,000-token figure is Anthropic's example threshold for its own models at that date (2024), not a universal limit; window sizes differ by model.
- S3: the 39% and 84% are Anthropic's own results on an internal agentic-search evaluation; not independent.
- S5: older (Dec 2024); tooling has since changed.

## Numbers
- 200,000 tokens, about 500 pages: size under which a knowledge base can go whole into the prompt. S4, 19 Sep 2024. Model-specific.
- Memory tool plus context editing improved performance 39% over baseline; context editing alone 29%; in a 100-turn web-search evaluation context editing cut token use 84%. S3, 29 Sep 2025. Anthropic's own evaluation.
- Contextual retrieval: top-20-chunk retrieval failure rate fell 35% (5.7% to 3.7%), 49% (to 2.9%) with BM25 added, 67% (to 1.9%) with reranking. S4, 19 Sep 2024. Anthropic's own tests.
- Memory tool view truncates text of files longer than 16,000 characters; memory handler example caps. S2 (current).
- Any makerspace example (manual length, token cost per request, number of students) would be "illustrative, not from a source". I found no per-token price in the pages read, so price figures are not sourced.

## Community
LangChain Forum, https://forum.langchain.com/ . Checked 9 Dec 2026: the "latest" page listed ten topics all dated 9 Dec 2026, including "How to manage long-term conversation memory using LangGraph?" and others on agents and tool execution. About 499 topics total at the front page. Active and real; it is framework-specific (LangChain/LangGraph), so Riley should expect framework talk. Reddit could not be opened by my tool, so no subreddit is recommended.

## Not found
- No source read gives a rule for how large a manual chunk should be or for how to pick between full-prompt and RAG for the makerspace manuals beyond the S4 200,000-token remark.
- No source read on how a plain chat model keeps conversation history between turns (that the app resends the full message list each call). The memory docs imply it ("sends the conversation back") but I have no exact statement; a lesson claiming it should be flagged as unsourced or get a messages-API docs page.
- No source read on cost: that billed input tokens grow with context length each step. Needs a pricing or token-counting docs page.
- I did not read the Anthropic multi-agent research post or the "Effective harnesses for long-running agents" article.
