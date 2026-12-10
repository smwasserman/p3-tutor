# Sources for O3: context and memory in an agent

Objective: Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory.
Learner fit: builds a makerspace assistant that answers from long machine manuals and must remember each student's training status between visits; small budget, so cost per request matters. Python-comfortable, has not called a model from code.

## Sources (all opened and read with WebFetch on 2026-12-09)

1. **PRIMARY.** "Effective context engineering for AI agents". Anthropic Engineering (Applied AI team), published Sep 29, 2025. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
   Trust: the model maker's engineering team writing about exactly this topic. Covers context window, context rot, compaction, note-taking memory, just-in-time retrieval and sub-agents.
2. "Context windows". Claude API docs, Anthropic. https://platform.claude.com/docs/en/build-with-claude/context-windows (the docs.claude.com URL redirects here)
   Trust: official documentation. Shows how history accumulates turn by turn and what counts toward the window.
3. "Memory tool". Claude API docs, Anthropic. https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
   Trust: official documentation. Shows memory across sessions as files the agent reads and writes through tool calls, stored by the application.
4. "LLM Powered Autonomous Agents". Lilian Weng, Lil'Log, June 23, 2023. https://lilianweng.github.io/posts/2023-06-23-agent/
   Trust: widely cited survey by an OpenAI researcher. Origin of the short-term versus long-term memory framing for agents.
5. "Introducing Contextual Retrieval". Anthropic, Sep 19, 2024 (research and writing by Daniel Ford). https://www.anthropic.com/news/contextual-retrieval
   Trust: first-party write-up with measured results. Explains retrieval (RAG) and when you do not need it.
6. "Building effective agents". Anthropic Engineering, Dec 19, 2024 (Erik S. and Barry Zhang). https://www.anthropic.com/engineering/building-effective-agents
   Trust: widely used practitioner reference. Used only for the "augmented LLM" definition.

## Claims

Context window
- C1. Context is everything the model sees when it generates. Source 1: "Context refers to the set of tokens included when sampling from a large-language model (LLM)." Source 2: "The 'context window' refers to all the text a language model can reference when generating a response, including the response itself."
- C2. The context window is a working memory, different from the training data. Source 2: "represents a 'working memory' for the model."
- C3. Between steps within a session the model keeps nothing itself: each request carries the whole history and previous turns are included in the next input. Source 2: "Input phase: Contains all previous conversation history plus the current user message"; "previous turns are preserved completely." (Inference for the lesson, from this and the fact the app sends the `messages` list: what is "kept between steps" is whatever the app resends.)
- C4. Everything counts toward the window, including tool results and tool definitions. Source 2: "Everything in the request counts toward the context window: the system prompt, every message in `messages` (including tool results, images, and documents), and your tool definitions."
- C5. The window is finite; past the limit, output is cut off or the request is rejected. Source 2: "If the input alone already exceeds the model's context window, the API returns a 400 `invalid_request_error`". Source 4: "It is short and finite, as it is restricted by the finite context window length of Transformer."
- C6. More context is not automatically better (context rot). Source 2: "more context isn't automatically better. As token count grows, accuracy and recall degrade, a phenomenon known as context rot." Source 1: "the model's ability to accurately recall information from that context decreases."; "LLMs have an 'attention budget'".
- C7. Cost link: tokens in the window are what is billed; kept thinking blocks "are billed as input tokens, like the rest of the conversation history" (Source 2). Prompt caching "changes what you pay for those tokens, not whether they count" (Source 2). So long histories resent each step cost more per request. (The step "resent each step, so cost grows" is an inference from C3 plus billing; Source 2 states the billing of input tokens.)

Managing context within a session
- C8. Compaction: summarize a conversation nearing the limit and restart with the summary. Source 1: "Compaction is the practice of taking a conversation nearing the context window limit" (then summarizing it into a fresh window). Source 2: "Compaction automatically summarizes earlier parts of the conversation on the server".
- C9. Clearing old tool results is a lighter way to free space. Source 2: "Tool result clearing: Clear old tool results in agentic workflows". Source 1 calls it the lightest form of compaction.
- C10. Just-in-time retrieval: keep lightweight references and load content only when needed. Source 1: "maintain lightweight identifiers (file paths, stored queries, web links, etc.)". Source 3: "Rather than loading all relevant information up front, an agent records what it learns in memory files and reads them back on demand."
- C11. Sub-agents work in their own clean context and return a summary. Source 1: "returns only a condensed, distilled summary of its work" (typically 1,000 to 2,000 tokens per Source 1). Use only as a pointer; multi-agent is a later objective.

Between sessions: notes as memory
- C12. A new session starts with an empty window, so anything to be remembered must be saved outside it. Source 1: "the agent regularly writes notes persisted to memory outside of the context window." Source 3: files "persist between sessions, building up knowledge over time without keeping everything in the context window."
- C13. Memory is built from ordinary tool calls that the application carries out. Source 3: "The memory tool operates client-side: Claude requests file operations, and your application runs them." The app decides where it is stored (per-user directory or database keys): "The `/memories` path is a prefix that your handler maps onto real storage, such as a per-user directory or keys in a database."
- C14. The agent reads memory at the start and saves progress as it works. Source 3 system prompt text: "ALWAYS VIEW YOUR MEMORY DIRECTORY BEFORE DOING ANYTHING ELSE." and "Your context window might be reset at any moment, so you risk losing any progress that is not recorded in your memory directory."
- C15. Weng's framing: short-term memory is in-context; long-term memory is an external store reached by retrieval. Source 4: "Long-term memory as the external vector store that the agent can attend to at query time, accessible via fast retrieval."; "The external memory can alleviate the restriction of finite attention span."
- C16. Memory needs care: caps on file size, expiry, no sensitive data, path checks. Source 3: "Track memory file sizes and cap how large a file can grow."; "Periodically delete memory files that haven't been accessed in a long time."; "Claude usually refuses to write sensitive information to memory files. For stronger guarantees, add validation".
- C17. Compaction and memory work together. Source 3: "compaction keeps the active context small without client-side bookkeeping, and memory preserves the information that must survive summarization."

Retrieval as memory
- C18. RAG retrieves relevant pieces from a knowledge base and adds them to the prompt. Source 5: "RAG is a method that retrieves relevant information from a knowledge base and appends it to the user's prompt" (quote as rendered by the fetch tool; check wording against the page before quoting verbatim).
- C19. If the knowledge is small enough, put it all in the prompt; otherwise retrieve. Source 5: smaller than "200,000 tokens (about 500 pages of material)" can go straight in the prompt; "For larger knowledge bases that don't fit within the context window, RAG is the typical solution." Caveat: this was Anthropic's 2024 figure for a 200k window; the current docs list windows up to 1M (Source 2), and Source 2 says more context is not automatically better, so the 500-page rule is a guide, not a limit, and cost per request is a separate reason to retrieve.
- C20. Retrieval pipeline: split documents into chunks (usually no more than a few hundred tokens), turn them into embeddings, rank; BM25 does exact word matching and suits identifiers and technical terms. Source 5. Relevant to machine model numbers and part names in manuals.
- C21. Retrieval can miss. Source 5 reports a top-20 chunk failure rate of 5.7% for standard embedding retrieval, 3.7% with contextual embeddings, 2.9% with contextual embeddings plus contextual BM25, 1.9% with reranking added. These are Anthropic's results on its own test datasets, not a guarantee for other data.
- C22. Retrieval can be done by the agent as a tool call it chooses to make. Source 6: "The basic building block of agentic systems is an LLM enhanced with augmentations such as retrieval, tools, and memory."

Attribution
- "Context rot" and "attention budget": used in Anthropic's Source 1 (Applied AI team) and defined in Source 2. Do not credit them to a named person.
- Short-term versus long-term memory for agents: from Lilian Weng's 2023 post (Source 4), as an analogy to human memory. Do not present it as a formal standard.
- The memory tool and its `/memories` design are Anthropic's product feature; other frameworks do this differently. The lesson should teach the pattern (notes saved outside the window, read back on demand) and not the product.
- Contextual Retrieval (adding context to each chunk before embedding) is Anthropic's 2024 technique, not the definition of RAG.

Caveats
- Source 2 says model context sizes vary (200k up to 1M tokens, by model) and Source 2 says some products manage the window with "first in, first out" rolling. Do not state one number as universal.
- Source 3 is about one vendor's API; the tool and the model list change. Source 2 and 3 are dated by version; both fetched 2026-12-09.
- Source 4 is from 2023 and predates tool-based memory; use it for the concepts only.

## Numbers
- 200,000 tokens, about 500 pages: Anthropic's rule of thumb for fitting a knowledge base in the prompt (Source 5, Sep 2024).
- Context window sizes: 1M tokens for the listed newer models, 200k for others (Source 2, fetched 2026-12-09). Output up to 128k tokens on 1M models.
- Chunks usually "no more than a few hundred tokens" (Source 5).
- Sub-agent summaries typically 1,000 to 2,000 tokens (Source 1, Sep 2025).
- Retrieval failure rates 5.7%, 3.7%, 2.9%, 1.9% (Source 5).
- Memory tool: `view` truncates text over 16,000 characters (Source 3).
- Any makerspace example (manual size in pages, tokens per page, price per token, number of students) is "illustrative, not from a source". No model prices were read, so do not quote one.

## Community
- LangChain Forum, https://forum.langchain.com/latest. Checked 2026-12-09: topics with last activity on Dec 4 to Dec 9, 2026, several replies each. Memory and retrieval topics were visible, for example "How to manage long-term conversation memory using LangGraph?" and "Preserving Section Headings as Metadata in Document Retrieval Pipelines". It is a vendor-run forum for LangChain and LangGraph users, so discussion is framework-specific, but it is active and real.
- r/AI_Agents on Reddit was named by a search result but could not be opened (fetch blocked), so it is not recommended as checked. Hugging Face forum also returned 403.

## Not found
- No read source gives the price per token or a cost estimate for a typical agent request; the lesson must use an illustrative example.
- No source read says how much of a window is "too much" in practice. Source 1 and 2 only say recall degrades as it grows.
- No source read gives a rule for how to decide which student data to save versus discard; the lesson should present this as a design choice, using C16 as the cautions.
- Source 5's exact RAG definition sentence came through the fetch tool summary; confirm the wording on the page before quoting.
