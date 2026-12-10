# Sources for O3: context and memory in an agent

Learner context: Riley is designing a makerspace assistant that answers from long machine manuals, checks a booking calendar, and must remember each student's training status between visits. Python-comfortable, new to calling models, small budget.

## Sources (all opened and read)

1. **PRIMARY: "Effective context engineering for AI agents"**, Anthropic Engineering team (Prithvi Rajasekaran, Ethan Dixon, Carly Ryan, Jeremy Hadfield, with contributions from others), 29 Sep 2025. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
   Trustworthy: primary engineering article by the model maker, covering exactly context, retrieval, notes and compaction for agents.
2. **"Context windows"**, Claude Platform Docs, Anthropic. https://platform.claude.com/docs/en/build-with-claude/context-windows
   Trustworthy: official documentation; precise on what counts toward the window and how turns accumulate.
3. **"Memory tool"**, Claude Platform Docs, Anthropic. https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
   Trustworthy: official documentation of file-based memory persisting between sessions, with the multisession pattern.
4. **"Introducing Contextual Retrieval"**, Anthropic, 19 Sep 2024. https://www.anthropic.com/news/contextual-retrieval
   Trustworthy: Anthropic's own write-up of retrieval (RAG) for knowledge bases too big for the window.
5. **"Managing context on the Claude Developer Platform"** (context editing and memory tool announcement), Anthropic, 29 Sep 2025. https://claude.com/blog/context-management (the old anthropic.com/news/context-management URL redirects here)
   Trustworthy: Anthropic announcement; source of the performance figures, which are vendor-run internal evaluations.

Note: the docs are written around Claude, but the ideas are general. Mission says comparing companies is out of scope, so the lesson should teach the concepts and use these as the reference.

## Claims

1. Context is the set of tokens the model sees when it generates. Everything the model can use in one step must be in it.
   - Source 1: "Context refers to the set of tokens included when sampling from a large-language model (LLM)."
   - Source 2: the context window is "all the text a language model can reference when generating a response, including the response itself... a 'working memory' for the model", distinct from the training data.
2. Everything in the request counts: system prompt, every message including tool results, and tool definitions; the output counts too.
   - Source 2: "Everything in the request counts toward the context window: the system prompt, every message in `messages` (including tool results, images, and documents), and your tool definitions."
3. Between steps, the model keeps nothing by itself; the history is carried forward by being resent, so it grows each turn (and each step of an agent loop adds a tool call and result).
   - Source 2: "each user message and assistant response accumulates within the context window, and previous turns are preserved completely." Also "The input and output of turn 1 become part of the input of turn 2."
   - Attribution/caveat: the doc describes the standard API pattern. Source 2 footnote: chat interfaces "can also manage the context window on a rolling 'first in, first out' basis." The phrase "the API is stateless" is my inference from the turn-accumulation description, not a quote; do not attribute it.
4. The window is a limit, and bigger is not automatically better. More tokens degrade recall (context rot), so what is put in matters as much as the space.
   - Source 2: "more context isn't automatically better. As token count grows, accuracy and recall degrade, a phenomenon known as context rot."
   - Source 1: "Context, therefore, must be treated as a finite resource with diminishing marginal returns." Source 1 attributes this to a limited "attention budget"; the post says studies have uncovered "context rot".
5. Overflow is a hard limit: if input alone exceeds the window, the API returns an error ("prompt is too long", HTTP 400); otherwise generation can be cut off.
   - Source 2: "If the input alone already exceeds the model's context window, the API returns a 400 `invalid_request_error`".
6. Cost link: every step resends the whole context as input, so a longer context costs more per request. Source 2 says input tokens are reported in `usage`, and prompt caching "changes what you pay for those tokens, not whether they count." Source 1 supports the idea of keeping context small ("smallest set of high-signal tokens" is the post's framing; the exact wording was not verified in the page text I received, so paraphrase rather than quote). The statement "cost scales with tokens" is general API billing; pricing page was not opened (see Not found).
7. Ways to manage a growing context within a session:
   - Compaction: "Compaction is the practice of taking a conversation nearing the context window limit, summarizing its contents" and restarting with the summary (Source 1). Caveat from Source 1: too-aggressive compaction can lose details that matter later.
   - Clearing old tool results (context editing): "automatically clears stale tool calls and results from within the context window when approaching token limits" (Source 5).
8. Between sessions, the model remembers nothing unless the application stores something. Memory in agents is stored outside the context window and loaded back in.
   - Source 1: structured note-taking, or agentic memory, is where "the agent regularly writes notes persisted to memory outside of the context window."
   - Source 3: the memory tool "lets Claude store and retrieve information across conversations in a directory of memory files... files that persist between sessions, building up knowledge over time without keeping everything in the context window."
9. Memory is the application's job: the model only asks for file operations and the app runs them against storage the developer controls.
   - Source 3: "The memory tool operates client-side: Claude requests file operations, and your application runs them." and "Memory lives entirely in your application."
   - Source 3 shows memory is just the same tool-call loop as the learner met in O2 (view, create, str_replace, insert, delete, rename).
10. Memory lets an agent resume work and not re-explore. Pattern: read memory at session start, update a progress log at the end.
    - Source 3: "Each new session opens by reading those memory files." and "Before a session ends, it updates the progress log".
    - Source 3 prompt text: "ASSUME INTERRUPTION: Your context window might be reset at any moment".
11. Memory needs care: path traversal, sensitive data, file size caps, expiry.
    - Source 3: "Your implementation must validate every path in every command"; "Claude usually refuses to write sensitive information to memory files. For stronger guarantees, add validation"; "Periodically delete memory files that haven't been accessed in a long time." Relevant to Riley storing student training status (personal data: keep it minimal and under the team's control).
12. Retrieval: when material is too big for the window, retrieve only relevant pieces and put them in the prompt (RAG).
    - Source 4: "RAG is a method that retrieves relevant information from a knowledge base and appends it to the user's prompt." and "For larger knowledge bases that don't fit within the context window, RAG is the typical solution."
    - Caveat/threshold: Source 4 says a knowledge base "smaller than 200,000 tokens (about 500 pages of material)" can simply go in the prompt, with no RAG. The post was from Sep 2024; windows are larger now (Source 2 lists 1M-token windows for many models), but Source 2 and Source 1 still warn that more is not better, so the case for retrieval also rests on recall and cost, not only fit. Whether Riley's manuals fit is unknown; ask for the manuals' size.
13. Good retrieval often combines meaning-based search (embeddings) with exact keyword search (BM25); chunk context and reranking help.
    - Source 4: "Embeddings+BM25 is better than embeddings on their own." Contextual Embeddings plus Contextual BM25 "reduced the top-20-chunk retrieval failure rate by 49%"; with reranking, 67%. Caveat: these are Anthropic's own results on its test datasets; do not present as guaranteed. Relevant to part numbers and machine model names (exact match) in manuals.
14. Retrieval can be done up front or just-in-time. In just-in-time, the agent keeps light references (file paths, stored queries, links) and loads data with tools when needed.
    - Source 1: agents "maintain lightweight identifiers (file paths, stored queries, web links, etc.)" and load data at runtime using tools. Caveat from Source 1: "The hybrid strategy might be better suited for contexts with less dynamic content, such as legal or finance work." (a mix of upfront retrieval and exploring).
    - Source 3: "Memory supports just-in-time context retrieval."
15. Choosing among compaction, notes, and sub-agents depends on the task.
    - Source 1: "The choice between these approaches depends on task characteristics." Per the page summary: compaction suits long back-and-forth, note-taking suits iterative work with milestones, sub-agents suit parallel research. (The mapping is as summarised by the fetch tool; check wording before quoting it.) Sub-agents "can handle focused tasks with clean context windows" (links to a later objective on multi-agent).
16. Combining memory with context management helps, in the vendor's test.
    - Source 5: "combining the memory tool with context editing improved performance by 39% over baseline"; "Context editing alone delivered a 29% improvement" (internal evaluation set for agentic search). Caveat: vendor-run, internal evaluation, not independent.
    - Source 3: "compaction keeps the active context small... and memory preserves the information that must survive summarization."

### Attribution notes
- "Context rot" is described in Source 1 as something "studies have uncovered"; Source 2 names it as a phenomenon. Do not credit Anthropic with coining it; neither source says it did.
- "Context engineering" is framed by Anthropic's Engineering team in Source 1 as the progression of prompt engineering. Do not credit a specific person; no individual is named for the term in the page I read.
- RAG: Source 4 describes it as a method and does not credit its origin. Do not name an inventor.
- "Memory" in Source 3 means files written by the app on behalf of the model, not a built-in property of the model.

## Numbers
- 200,000 tokens (about 500 pages): size below which a knowledge base can go straight in the prompt. Source 4, Sep 2024.
- Context window sizes: 1M tokens for many current Claude models, 200k for others; one request may include up to 600 images or PDF pages (100 for 200k models). Source 2 (read 2026-12-09). Single request up to 128k output tokens on 1M models.
- Retrieval failure rate reductions: 49% (contextual embeddings + contextual BM25), 67% (with reranking). Source 4, vendor tests.
- 39% and 29% performance improvements, and 84% token reduction in a 100-turn web search evaluation. Source 5, 29 Sep 2025, vendor internal evals.
- Memory view truncates text over 16,000 characters; error above 999,999 lines. Source 3.
- Any per-token price: not read. Illustrative example only: a 50-step loop where each step resends a 20,000-token context sends 1,000,000 input tokens in total. Illustrative, not from a source (arithmetic only).

## Community
- LangChain Forum, https://forum.langchain.com/ (opened 2026-12-09). Active: its /latest page showed many topics dated 9 Dec 2026, including "How to manage long-term conversation memory using LangGraph?" and a retrieval-pipeline topic ("Preserving Section Headings as Metadata in Document Retrieval Pipelines"). Talking Shop category: 200 topics. Caveat: run by a framework vendor (LangChain), so discussion leans toward its tools; useful for practitioner questions on agent memory and retrieval, not neutral.
- Reddit r/LangChain could not be opened by my tool, so it is not recorded.

## Not found
- No independent (non-vendor) evaluation of the memory or context-editing figures.
- Pricing page not opened: no sourced per-token price, and no source quoted directly for "longer context costs more" beyond the usage and caching statements in Source 2. Model-specific price notes in Source 2 say long-context requests bill at standard pricing except Haiku 5.5 over 100,000 tokens (paraphrase, from the page).
- No source on how many manual pages or what chunk size is best for machine manuals; that depends on Riley's documents.
- Per-student memory design (what to store about training status, privacy rules at the university) has no source; only Source 3's general security cautions.
- The exact "smallest set of high-signal tokens" wording in Source 1 was seen only in a search summary, not in the fetched page text; do not quote it.
