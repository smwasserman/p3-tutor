# Sources for O3: context and memory in an agent

Learner: Riley, building a makerspace assistant (answers from long machine manuals, books equipment, must remember each student's training status between visits). Python-comfortable, never called a model from code, small model budget.

## Sources (all opened and read)

1. **PRIMARY. Effective context engineering for AI agents.** https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. Anthropic Applied AI team (Prithvi Rajasekaran, Ethan Dixon, Carly Ryan, Jeremy Hadfield), 29 Sep 2025. Trustworthy: the builders of Claude writing on agent practice; it is the source the API docs themselves point to. Covers window, context rot, just-in-time retrieval, notes, compaction, sub-agents.
2. **Context windows (Claude Platform docs).** https://platform.claude.com/docs/en/build-with-claude/context-windows. Anthropic official documentation. Trustworthy: first-party, current. Covers what counts toward the window, accumulation across turns, sizes, compaction, overflow.
3. **Memory tool (Claude Platform docs).** https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool. Anthropic official documentation. Trustworthy: first-party; gives a concrete picture of notes persisted between sessions.
4. **Introducing Contextual Retrieval.** https://www.anthropic.com/news/contextual-retrieval. Daniel Ford, Anthropic, 19 Sep 2024. Trustworthy: first-party, gives measured results and states the limits of the method. Covers retrieval (RAG), chunks, embeddings, BM25, when not to bother.
5. (Pointed to by sources 2 and 3, NOT opened by me, so not relied on: Effective harnesses for long-running agents.)

## Claims

Attribution rule: "context rot" and "attention budget" are Anthropic's wording in source 1; do not credit them to a wider field as a coined standard term. "Contextual Retrieval" is Anthropic's named technique (source 4); plain RAG is not.

1. The context window is everything the model can see when it answers, and it is the model's working memory, not its training data.
   - Source 2: "The “context window” refers to all the text a language model can reference when generating a response, including the response itself." Also "represents a “working memory” for the model."
   - Source 1: "Context refers to the set of tokens included when sampling from a large-language model (LLM)."
2. Everything sent counts toward the window: system prompt, all messages, tool results, tool definitions, and the model's own output.
   - Source 2: "Everything in the request counts toward the context window: the system prompt, every message in `messages` (including tool results, images, and documents), and your tool definitions."
3. Between steps (and turns), what is "kept" is what the application sends again: each turn's input and output become part of the next turn's input, so history accumulates until the limit.
   - Source 2: "each user message and assistant response accumulates within the context window, and previous turns are preserved completely."
   - Source 2 diagram text: "The input and output of turn 1 become part of the input of turn 2".
   - Tool results from the agent loop sit in this same history (source 2 diagram: turn 2 input includes "Tool use", "Tool result").
4. More context is not automatically better: accuracy and recall drop as it grows ("context rot"), so curate it.
   - Source 2: "more context isn’t automatically better. As token count grows, accuracy and recall degrade, a phenomenon known as *context rot*."
   - Source 1: "Context, therefore, must be treated as a finite resource with diminishing marginal returns." and "LLMs have an "attention budget" that they draw on when parsing large volumes of context."
   - Caveat: source 1 frames context rot via needle-in-a-haystack style benchmarks and says the degradation is a gradient, not a hard cliff (not quoted from the page I read; do not state it as a hard limit).
5. When the conversation nears the limit, it can be compacted (summarized) and old tool results cleared, at the risk of losing detail.
   - Source 1: "Compaction is the practice of taking a conversation nearing the context window limit"; "overly aggressive compaction can result in the loss of subtle but critical context".
   - Source 2: "Compaction automatically summarizes earlier parts of the conversation on the server"; context editing offers "Tool result clearing: Clear old tool results in agentic workflows".
6. Between sessions, nothing is kept unless the application saves it. Persistent memory is notes written outside the window and read back later.
   - Source 1: "the agent regularly writes notes persisted to memory outside of the context window."
   - Source 3: "Claude can create, read, update, and delete files that persist between sessions, building up knowledge over time without keeping everything in the context window."
   - Source 3: "Memory lives entirely in your application." and "Claude only requests memory operations. Your application runs each request against storage you control". So the team decides where a student's training status is stored.
   - Source 3 system-prompt text: "ASSUME INTERRUPTION: Your context window might be reset at any moment, so you risk losing any progress that is not recorded in your memory directory."
7. Notes and retrieval are the same just-in-time idea: keep light pointers or notes, load the content only when needed.
   - Source 3: "Rather than loading all relevant information up front, an agent records what it learns in memory files and reads them back on demand."
   - Source 1: "maintain lightweight identifiers (file paths, stored queries, web links, etc.)".
   - Caveat (source 1): "runtime exploration is slower than retrieving pre-computed data." and "the most effective agents might employ a hybrid strategy". The decision "depends on the task".
8. Retrieval (RAG) = find the relevant pieces of a large knowledge base and add them to the prompt; documents are split into chunks, and found by embeddings (meaning) and/or BM25 (exact words).
   - Source 4: "RAG is a method that retrieves relevant information from a knowledge base and appends it to the user's prompt"; chunks "usually no more than a few hundred tokens"; embeddings "can miss crucial exact matches"; BM25 uses "lexical matching to find precise word or phrase matches". Relevance for Riley: machine model numbers and part names are exact-match terms.
   - Hybrid results merged with "rank fusion techniques."
9. For a small knowledge base, skip retrieval and put it all in the prompt.
   - Source 4: "If your knowledge base is smaller than 200,000 tokens" (about 500 pages per the article), then include it whole, and prompt caching makes this faster and cheaper. Caveat: "as your knowledge base grows, you'll need a more scalable solution."
   - Applies to Riley's design decision: check the total manual size before building retrieval. Note 200,000 tokens is a 2024 figure; current windows are larger (see Numbers) but source 1/2 warn about context rot and cost still applies.
10. Plain chunk retrieval can lose context, and adding chunk-specific context improves it, with measured gains.
    - Source 4: traditional RAG "often destroy[s] context"; fix is "prepending chunk-specific explanatory context to each chunk."
    - Caveat: results are Anthropic's own experiments; the article advises running evals on your own use case; reranking "inevitably adds a small amount of latency"; "more information can be distracting for models".
11. A sub-agent with its own clean window can do a focused task and return only a summary (a way to keep the main context small).
    - Source 1: "specialized sub-agents can handle focused tasks with clean context windows."; "returns only a condensed, distilled summary of its work". (Belongs mostly to a later multi-agent objective; mention lightly.)
12. Context size ties to cost: input tokens (history, tool definitions, retrieved text) are sent and counted on each request, so a longer context costs more per request.
    - Source 2 supports what counts and that "prompt caching changes what you pay for those tokens, not whether they count." Source 2 points to a token counting API to "estimate a request before you send it". The page I read does not give a per-token price; see Not found.

## Numbers

- Context window sizes (source 2, current docs, read 2026-12-09): 1M tokens for the listed newer models (e.g. Claude Sonnet 5.5, Opus 5.5, Haiku 5.5); "Other Claude models have a 200k-token context window." Up to 128k output tokens per request on 1M models. Haiku 5.5: "prompts over 100,000 tokens cost more"; other 1M models billed at standard pricing. Sizes change by model and date; tell Riley to check the models table.
- 200,000 tokens, about 500 pages: threshold for "just include everything" (source 4, Sep 2024).
- Chunks: "no more than a few hundred tokens" (source 4). 20 chunks worked best of the options they tested (source 4).
- Contextual retrieval failure-rate (1 minus recall@20) cuts: 35% (5.7% to 3.7%) with contextual embeddings; 49% (5.7% to 2.9%) adding contextual BM25; 67% (to 1.9%) adding reranking (source 4, Anthropic's own tests, Sep 2024).
- One-time contextualizing cost "$1.02 per million document tokens" (source 4, 2024, with prompt caching; likely outdated pricing).
- Memory tool: view truncates text over 16,000 characters (source 3).
- Any makerspace example (manual page counts, tokens per page, visits per student) would be "illustrative, not from a source".

## Community

LangChain Forum, https://forum.langchain.com/ (official forum for people building agentic applications). Opened the "latest" page on 2026-12-09: many topics with activity the same day (Dec 8-9, 2026), with replies. Relevant live threads included "How to manage long-term conversation memory using LangGraph?" (Dec 9, 2026) and "Preserving Section Headings as Metadata in Document Retrieval Pipelines" (Dec 5, 2026). Real and active. Caveat: it is tied to LangChain/LangGraph tooling, and the mission excludes comparing vendors, so use it for ideas on memory and retrieval, not for choosing a product. (Reddit could not be fetched, so r/LangChain and similar were not checked.)

## Not found

- A source I opened that gives the per-token price or a worked cost-per-request example; source 2 only shows what counts and refers to pricing pages.
- A source I opened that defines "session" versus "conversation" formally; I used source 3's usage ("persist between sessions").
- An independent (non-Anthropic) academic source on context rot; sources 1 and 2 both come from Anthropic.
- A source on the small-manual-versus-RAG decision beyond source 4's 200k-token rule of thumb.
- Guidance specific to a student-record memory (privacy of per-student data). Source 3 only says to avoid sensitive data in memory files and cap sizes; add expiry ("Periodically delete memory files that haven’t been accessed in a long time").
