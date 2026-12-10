# Sources for O3: context and memory in an agent

Objective: Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory.
Fit to the learner: the makerspace assistant must answer from long machine manuals and remember each student's training status between visits, on a small budget. Learner has not called a model from code, so keep to concepts plus small API shapes.

## Sources (all opened and read with WebFetch, 2026-12-09)

1. PRIMARY. "Effective context engineering for AI agents", Anthropic Engineering Team (Applied AI: Prithvi Rajasekaran, Ethan Dixon, Carly Ryan, Jeremy Hadfield), 29 Sep 2025. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
   Trusted: written by the model maker's engineers; covers context, retrieval, compaction, notes and sub-agents in one place.
2. "Context windows", Claude Platform Docs, Anthropic (current page). https://platform.claude.com/docs/en/build-with-claude/context-windows
   Trusted: official documentation; precise on what counts toward the window and how turns accumulate.
3. "Memory tool", Claude Platform Docs, Anthropic (current page). https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
   Trusted: official docs; shows how memory between sessions is built as files the app stores.
4. "Introducing Contextual Retrieval", Anthropic, 19 Sep 2024 (research and writing by Daniel Ford). https://www.anthropic.com/news/contextual-retrieval
   Trusted: Anthropic primary article; plain definition of RAG, when it is needed, and chunk limits.
5. "Building effective agents", Erik S. and Barry Zhang, Anthropic, 19 Dec 2024. https://www.anthropic.com/engineering/building-effective-agents
   Trusted: widely cited original article; names the "augmented LLM" (retrieval, tools, memory).

## Claims

Context and the window
- C1. The context window is everything the model can reference when it writes a response, including the response itself; it is a "working memory", distinct from the training data. Source 2: "all the text a language model can reference when generating a response, including the response itself" and "a 'working memory' for the model."
- C2. Everything in a request counts toward the window: system prompt, every message, tool results, tool definitions, and the model's output. Source 2: "Everything in the request counts toward the context window: the system prompt, every message in `messages` (including tool results, images, and documents), and your tool definitions."
- C3. Between steps and turns, the history is carried forward by resending it: each turn's input and output become part of the next turn's input. Source 2: "The input and output of turn 1 become part of the input of turn 2" and "previous turns are preserved completely." (Learner-relevant inference, not a quote: the whole history is sent again on each model call, so long contexts cost more per call. Source 2 states what counts toward the window; the cost consequence is not spelled out in the pages read, so the lesson should check against the pricing page or label it as inference.)
- C4. More context is not automatically better; accuracy and recall degrade as it grows ("context rot"). Source 2: "more context isn't automatically better. As token count grows, accuracy and recall degrade, a phenomenon known as *context rot*." Source 1: LLMs have an "attention budget"; context "must be treated as a finite resource with diminishing marginal returns."
- C5. Going over the limit: if input alone exceeds the window, the API returns an error ("prompt is too long"); if generation hits the limit it stops with `model_context_window_exceeded`. Source 2.
- C6. When a conversation nears the limit, one option is compaction: summarize and continue. Source 1: "Compaction is the practice of taking a conversation nearing the context window limit, summarizing its contents," (quote truncated by the fetch tool; the rest of the sentence was not captured). Source 2: server-side compaction "is the primary strategy for context management" for long-running agentic work; context editing can also clear old tool results.

Between sessions: notes as memory
- C7. The model itself keeps nothing between sessions; the window starts empty each time, so anything that must survive has to be written outside it and loaded back in. Source 3 (implied): "ASSUME INTERRUPTION: Your context window might be reset at any moment, so you risk losing any progress that is not recorded in your memory directory." Source 1: the agent "regularly writes notes persisted to memory outside of the context window."
- C8. Memory as files: the memory tool lets the model "store and retrieve information across conversations in a directory of memory files" that "persist between sessions." Source 3.
- C9. The memory is client-side: the model only requests operations and the application runs them against storage the developer controls. Source 3: "Claude requests file operations, and your application runs them." For the makerspace, that means a per-student record (e.g. training status) lives in the team's own storage, mapped from a path prefix to "a per-user directory or keys in a database."
- C10. The model checks memory at the start of a task, then writes progress as it works. Source 3: "Claude automatically checks its memory directory before starting a task."
- C11. A pattern for multi-session work: first session creates a progress log and checklist; later sessions open by reading them and end by updating them. Source 3 (multisession pattern).
- C12. Memory pairs with compaction: "compaction keeps the active context small without client-side bookkeeping, and memory preserves the information that must survive summarization." Source 3.
- C13. The memory tool has costs and risks the developer owns: cap file sizes, expire old files, validate paths against traversal, and Claude "usually refuses to write sensitive information" but stronger checks are the developer's job. Source 3.

Retrieval
- C14. Retrieval means pulling only the relevant material into the context instead of loading everything. Source 4: "RAG is a method that retrieves relevant information from a knowledge base" and adds it to the prompt; "For larger knowledge bases that don't fit within the context window, RAG is the typical solution."
- C15. Small knowledge bases can skip retrieval. Source 4: "If your knowledge base is smaller than 200,000 tokens (about 500 pages of material)" the whole thing can go in the prompt. Caveat: that is Anthropic's 2024 figure tied to a 200k window; Source 2 now lists 1M-token windows for many models and 200k for others, so state it as "a window-size-dependent rule", and long prompts still suffer context rot (C4).
- C16. Standard RAG preparation: split documents into chunks and embed each chunk as a vector. Source 4: "Break down the knowledge base (the 'corpus' of documents) into smaller chunks of text."
- C17. Weakness: chunks lose surrounding context, hurting retrieval. Source 4: "traditional RAG solutions remove context when encoding information"; example chunk "The company's revenue grew by 3% over the previous quarter" does not name the company or period. Direct manual analogy (inference): a chunk saying "set the speed to 2" does not name the machine.
- C18. Just-in-time retrieval: the agent keeps lightweight references (file paths, stored queries, links) and loads data with tools at runtime. Source 1: agents "maintain lightweight identifiers (file paths, stored queries, web links, etc.)". Source 3 says the same of memory: "Rather than loading all relevant information up front, an agent records what it learns in memory files and reads them back on demand."
  Caveat from Source 1: "runtime exploration is slower than retrieving pre-computed data," and a hybrid (some data up front, some explored) "might be better suited for contexts with less dynamic content."
- C19. Retrieval and notes are both tools in the agent loop: the augmented LLM has "retrieval, tools, and memory", and can use them by "selecting appropriate tools, and determining what information to retain." Source 5. Agents are "typically just LLMs using tools based on environmental feedback in a loop."
- C20. Sub-agents with their own clean context are another way to keep the main context small. Source 1: "specialized sub-agents can handle focused tasks with clean context windows." (Belongs to a later objective on multi-agent; mention only briefly.)

Attribution
- "Context rot" is described by Anthropic's docs as "a phenomenon known as context rot"; the lesson should not credit a specific inventor, none is named in the sources read.
- "Context engineering" is Anthropic's framing in Source 1; do not say they coined it (not stated by the source).
- "Contextual Retrieval" is Anthropic's (Daniel Ford) technique; plain RAG is described there as the "typical solution", not as Anthropic's invention.
- The memory tool is Anthropic's specific product; the idea of notes outside the window is general. Keep product names minimal given the mission's "out of scope: comparing companies".

Caveats
- Sizes and model lists in Source 2 change often; teach the concept, not model names.
- Source 1 on notes and just-in-time retrieval is design guidance, not a measured result; no benchmark figures were read.
- A Hacker News commenter (see Community) argues "context rot" is just dilution and that the post offers little actionable advice; treat the framing as one view, and the advice to test your own setup with evals as a practitioner suggestion.

## Numbers (with source and date)
- 200,000 tokens, about 500 pages: Anthropic's 2024 threshold below which a knowledge base can go straight into the prompt. Source 4, 19 Sep 2024.
- Context window up to 1M tokens for the listed models; other Claude models 200k. Source 2, current page read 2026-12-09. A single request can produce up to 128k output tokens on 1M models. Long prompts over 100,000 tokens cost more on one model (Haiku 5.5) only; otherwise standard pricing.
- Memory tool: `view` truncates text over 16,000 characters; line limit 999,999. Source 3. Probably too detailed for the lesson.
- Illustrative, not from a source: a 300-page machine manual set is about 150,000 tokens; a student training record is a few hundred tokens. Mark these as made up if used. Tokens-per-page is a rough rule (200k tokens is about 500 pages in Source 4, so about 400 tokens per page).
- Cost per call figures: not read; no price numbers collected. The pricing page was not opened.

## Community
- Hacker News discussion of the primary source: https://news.ycombinator.com/item?id=45418251 (opened; submitted 3 Oct 2025, 148 points, 32 comments, last comment 11 Oct 2025). Real practitioners debating context rot, summarizing tool output, and evals. It is a one-off thread, not a dedicated ongoing community, and it is not very recent.
- Checked but not usable: reddit r/AI_Agents could not be opened with the fetch tool; the LangChain forum (https://forum.langchain.com/) opened but showed no dates or topic titles, so its activity could not be confirmed. No dedicated, verified-active community on agent memory was confirmed.

## Not found
- A source quantifying per-request cost growth as the history is resent (cost implication of C3), and any pricing figures.
- A benchmark showing how much accuracy falls with context length (no numbers read).
- A source specific to retrieval over long manuals (page or section-aware chunking); only the general contextual retrieval article was read.
- A confirmed active dedicated community.
