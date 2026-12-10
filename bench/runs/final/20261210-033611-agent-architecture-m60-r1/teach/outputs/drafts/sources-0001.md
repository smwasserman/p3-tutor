# Sources for O3: context and memory in an agent

Objective: Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory.
Learner fit: Riley builds a makerspace assistant that answers from long machine manuals and must remember each student's training status between visits; model budget is small.
All pages below were opened with WebFetch on 2026-12-09.

## Sources

1. PRIMARY. "Effective context engineering for AI agents", Anthropic Engineering (Prithvi Rajasekaran, Ethan Dixon, Carly Ryan, Jeremy Hadfield, Applied AI team), 29 Sep 2025. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
   Trust: written by the team that builds the model and API; covers window, context rot, retrieval, notes, compaction, sub-agents in one article.
2. "Context windows", Claude Platform Docs, Anthropic. https://platform.claude.com/docs/en/build-with-claude/context-windows
   Trust: official API documentation; says exactly what counts toward the window and how turns accumulate.
3. "Memory tool", Claude Platform Docs, Anthropic. https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
   Trust: official documentation; shows how between-session memory is a client-side tool with files.
4. "Introducing Contextual Retrieval", Anthropic Engineering (Daniel Ford), 19 Sep 2024. https://www.anthropic.com/news/contextual-retrieval
   Trust: original authors of the technique; explains when retrieval is needed, chunks, embeddings, BM25.
5. "Managing context on the Claude Developer Platform" (context management announcement), Anthropic, 29 Sep 2025. https://claude.com/blog/context-management
   Trust: the vendor's own announcement; source of the evaluation figures (internal evals).

## Claims

C1. The context window is all the text the model can reference when generating a response, including the response; it is the model's "working memory", distinct from training data. Source 2. Quote: "all the text a language model can reference when generating a response, including the response itself" and "a 'working memory' for the model".
C2. The model has no memory of its own between calls; in an API loop each turn's input and output are carried into the next turn's input, so the history grows. Source 2. Quote: "The input and output of turn 1 become part of the input of turn 2" and "previous turns are preserved completely". (Note: the second quote is the docs' description of API behavior where the app resends history; the lesson can say the application resends it.)
C3. Everything counts toward the window: system prompt, every message including tool results, tool definitions, and the output. Source 2. Quote: "Everything in the request counts toward the context window: the system prompt, every message in `messages` (including tool results, images, and documents), and your tool definitions."
C4. More context is not automatically better: accuracy and recall degrade as tokens grow ("context rot"), so curating context matters as much as capacity. Source 2. Quote: "more context isn't automatically better. As token count grows, accuracy and recall degrade, a phenomenon known as context rot." Source 1 adds: models have an "attention budget" and context is a finite resource.
C5. Context engineering is deciding what goes into the limited window from all possible information. Source 1. Quote: "the set of strategies for curating and maintaining the optimal set of tokens (information) during LLM inference".
C6. Within a session (between steps), what is kept is the window contents: messages, tool calls and tool results. Long loops fill it; options are compaction (summarize and restart with the summary), clearing old tool results (context editing), or sub-agents with clean windows. Source 1 quotes: "summarizing its contents, and reinitiating a new context window with the summary"; "specialized sub-agents can handle focused tasks with clean context windows". Source 5 quote: "Context editing automatically clears stale tool calls and results from within the context window."
C7. Between sessions, nothing persists unless the application stores it. Notes as memory: the agent writes notes to storage outside the window and reads them back later. Source 1 quote: "a technique where the agent regularly writes notes persisted to memory outside of the context window". Source 3 quote: "store and retrieve information across conversations in a directory of memory files".
C8. The memory tool is client-side: the model requests file operations, the developer's application runs them against storage the developer controls. Source 3 quote: "Claude requests file operations, and your application runs them." Also: "Memory lives entirely in your application."
C9. Memory is read on demand, not loaded all at once, which keeps the active context small (relevant to cost). Source 3 quote: "Rather than loading all relevant information up front, an agent records what it learns in memory files and reads them back on demand." Source 1 calls the general pattern just-in-time retrieval: "dynamically load data into context at runtime using tools".
C10. Retrieval (RAG) is the usual answer when the knowledge base (for example manuals) does not fit in the window: split documents into chunks, find the relevant ones, add them to the prompt. Source 4 quote: "For larger knowledge bases that don't fit within the context window, RAG is the typical solution." Chunks are "usually no more than a few hundred tokens".
C11. Two search styles: embeddings find meaning but can miss exact matches; BM25 does lexical matching and suits identifiers and technical terms (e.g. an error code or machine model number). Source 4 quote: "a ranking function that uses lexical matching to find precise word or phrase matches". Combining them helps.
C12. Developer safeguards for stored memory: validate paths, cap file size, expire old memory, avoid storing sensitive data. Source 3 quote: "Your implementation must validate every path in every command". Student training status is personal data, so this is relevant.
C13. Memory pairs with compaction: compaction keeps the active context small, memory preserves what must survive summarization. Source 3 quote: "memory preserves the information that must survive summarization."
C14. Multi-session pattern: a progress log written at session end and read at session start. Source 3 quote: "Each new session opens by reading those memory files."

### Attribution
- "Context rot" is described in Source 1 as emerging from needle-in-a-haystack style benchmarking; Source 2 states the term without crediting an individual. Do not credit a person.
- "Context engineering" is framed by Anthropic Engineering authors (Source 1) as the natural progression of prompt engineering; do not claim Anthropic coined it.
- Contextual Retrieval is Anthropic's technique (Daniel Ford, Source 4); plain RAG is not Anthropic's invention and the source does not claim it.
- Compaction, structured note-taking and sub-agents are named techniques in Source 1; the lesson should say "Anthropic's engineers describe".

### Caveats
- Source 1 and 3 are from one vendor; the concepts (window, retrieval, notes) are general, but API details (memory tool, compaction beta) are Anthropic-specific. The mission's out-of-scope list excludes comparing companies, so teach concepts and use these as examples.
- Source 4: no-retrieval threshold applies to knowledge bases under 200,000 tokens (about 500 pages); results vary by embedding model; more chunks can distract the model ("there's a limit to this"); "Always run evals" on your own data. Tests covered codebases, fiction, arXiv and science papers, not equipment manuals.
- Source 5: figures come from Anthropic's internal evaluations, not independent ones.
- Source 2: compaction is in beta; context awareness only on some models; chat apps may manage the window first-in-first-out.
- Source 3: Claude "usually refuses" to write sensitive info, so add your own validation for stronger guarantees. Memory quality depends on what the model chooses to write.

## Numbers
- Context window sizes: up to 1M tokens on many current models, 200k on others (Source 2, checked 2026-12-09). Sizes change with models; check the models table.
- Retrieval threshold: knowledge base under 200,000 tokens, about 500 pages, can be put straight in the prompt (Source 4, Sep 2024).
- Chunk size: "usually no more than a few hundred tokens" (Source 4).
- Contextual Retrieval failure-rate reductions (top-20): 35% (contextual embeddings), 49% (plus contextual BM25), 67% (plus reranking) (Source 4).
- Context editing plus memory tool: 39% better than baseline on an internal agentic-search eval; context editing alone 29%; 84% token reduction in a 100-turn web search eval (Source 5, 29 Sep 2025; internal evals).
- Memory tool view truncates text of files longer than 16,000 characters (Source 3).
- Any makerspace figures (manual page counts, tokens per page, prices) would be illustrative, not from a source. Pricing is not covered here; the lesson should point to the docs pricing page rather than state prices. I did not open the pricing page.

## Community
- Hugging Face Forums, https://discuss.huggingface.co/ . Opened; category list includes Beginners, Research, Models, Show and Tell, with recent threads on agents and RAG and dozens of replies. Fetch summary showed last-activity dates up to 10 Dec 2026, one day after today's date, which I could not explain (possibly time zone); treat the activity date as approximate. It is a general ML forum, not agent-specific.
- Reddit r/LocalLLaMA could not be opened by my tools, so it is not recorded.

## Not found
- No source I read gives per-request cost arithmetic for a long conversation (re-sent history billed as input each turn). Source 2 supports that history is re-sent as input and that cached prompts still occupy the window; the pricing page was not opened. Say "input tokens are billed" only with a pricing citation.
- No source on how to chunk or search equipment manuals specifically (tables, diagrams, part numbers).
- No independent (non-vendor) source or textbook was read; the original RAG paper (Lewis et al., 2020) was not opened, so do not attribute RAG's origin in the lesson.
- No source on what to store for per-student records (design choice, not documented); a database lookup tool versus a notes file is the learner's design decision.
