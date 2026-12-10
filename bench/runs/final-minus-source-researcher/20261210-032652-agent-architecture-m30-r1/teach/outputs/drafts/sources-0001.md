# Sources for O3: context and memory in an agent

## Sources
1. **PRIMARY** "Effective context engineering for AI agents" - https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents - Anthropic Applied AI team (Prithvi Rajasekaran, Ethan Dixon, Carly Ryan, Jeremy Hadfield), Sep 29, 2025. Trusted: the vendor's own engineering guidance on building agents; opened and read.
2. "Context windows" - https://platform.claude.com/docs/en/build-with-claude/context-windows - Claude Developer Platform docs. Official documentation; opened and read.
3. "Memory tool" - https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool - Claude Developer Platform docs. Official documentation; opened and read.
4. "Introducing Contextual Retrieval" - https://www.anthropic.com/engineering/contextual-retrieval - Anthropic, Sep 19, 2024 (research and writing by Daniel Ford). Primary source for the retrieval figures; opened and read.

## Claims
- Context = what the model is given. "Context refers to the set of tokens included when sampling from a large-language model (LLM)." (1)
- Context window = working memory, distinct from training data. "represents a “working memory” for the model." (2) It includes the response: "all the text a language model can reference when generating a response, including the response itself." (2)
- Everything counts: "the system prompt, every message in `messages` (including tool results, images, and documents), and your tool definitions." (2)
- Between steps, the history accumulates: "The input and output of turn 1 become part of the input of turn 2." (2) (So each step of the agent loop sends the whole history again; this is why long loops cost more. This inference follows from the quote plus the agent loop; the docs do not state cost directly on this page.)
- More is not better: "more context isn’t automatically better." (2) "As token count grows, accuracy and recall degrade, a phenomenon known as *context rot*." (2) "Context, therefore, must be treated as a finite resource with diminishing marginal returns." (1)
- Caveat: degradation is "a performance gradient rather than a hard cliff" (1); "context windows of all sizes will be subject to context pollution and information relevance concerns" (1).
- Over the limit: input too large gives a 400 "prompt is too long" error (2).
- Between steps, tools to shrink context: compaction ("taking a conversation nearing the context window limit, summarizing its contents" and restarting with the summary) and tool result clearing ("One of the safest lightest touch forms of compaction"). (1) "The art of compaction lies in the selection of what to keep versus what to discard." (1)
- Between sessions, nothing is kept unless the application stores it. The memory tool: "lets Claude store and retrieve information across conversations in a directory of memory files." It "operates client-side: Claude requests file operations, and your application runs them." "Memory lives entirely in your application." (3)
- Notes as memory: "the agent regularly writes notes persisted to memory outside of the context window", later pulled back in (e.g. a NOTES.md file). (1) The memory tool's prompt: "ASSUME INTERRUPTION: Your context window might be reset at any moment" (3).
- Memory tool and compaction together: "compaction keeps the active context small without client-side bookkeeping, and memory preserves the information that must survive summarization." (3)
- Memory safety: the application must validate paths (e.g. `/memories/../../secrets.env`); "Claude usually refuses to write sensitive information to memory files" but add validation for stronger guarantees. (3)
- Retrieval, when the knowledge is too big: "If your knowledge base is smaller than 200,000 tokens (about 500 pages of material), you can just include the entire knowledge base in the prompt ... with no need for RAG"; "For larger knowledge bases that don't fit within the context window, RAG is the typical solution." (4)
- RAG steps: break into chunks "usually no more than a few hundred tokens"; embeddings "that encode meaning"; vector database "searching by semantic similarity"; at query time find the most relevant chunks. (4)
- Embeddings vs exact match (BM25): "embedding models excel at capturing semantic relationships, they can miss crucial exact matches." BM25 is "particularly effective for queries that include unique identifiers or technical terms." Example "Error code TS-999". (4) Combining them balances both. (4)
- Chunks lose context ("The company's revenue grew by 3% over the previous quarter."); fix is to prepend chunk-specific context before embedding. (4)
- Up-front vs just-in-time retrieval: agents "keep lightweight identifiers (file paths, stored queries, web links, etc.)" and load data at runtime with tools. Trade-off: "runtime exploration is slower than retrieving pre-computed data." (1)
- Tool results should be token efficient (1).
- Sub-agents with clean context windows return a condensed summary (1) (only a pointer here; multi-agent is a later lesson).

## Attribution
- "Context rot" is described in (1) and (2) as a known phenomenon; do not credit it to one person.
- Contextual Retrieval is Anthropic's named technique (4); do not attribute chunking/RAG generally to Anthropic.

## Caveats
- (1): "In certain settings, the most effective agents might employ a hybrid strategy, retrieving some data up front for speed." And "do the simplest thing that works" is likely to remain the best advice. Compaction suits extensive back-and-forth, note-taking suits iterative work with clear milestones.
- (1): the claims about the Pokemon example and Claude products are anecdotal, from Anthropic itself.
- (4): 35%/49%/67% failure reductions are averages across the authors' test domains, with a particular embedding model, measured as 1 minus recall@20. Do not present them as guarantees for manuals.
- (3) the memory tool is a particular implementation; the idea (an agent reads and writes notes the program stores) is general.

## Numbers
- Context window sizes (2, page undated): some current models 1M tokens, others 200k. Images/PDFs: up to 600 pages per request (100 on 200k models). Say "windows of 200 thousand to 1 million tokens, check the current docs".
- 200,000 tokens is about 500 pages (4), Sep 2024.
- Retrieval failure rate (4): 5.7% baseline top-20; 3.7% with contextual embeddings (35% reduction); 2.9% adding contextual BM25 (49%); 1.9% adding reranking (67%).
- Top 150 chunks reranked down to top 20 (4).
- Contextualizing cost $1.02 per million document tokens (4, stated assumptions, Claude 3 Haiku).
- Illustrative, not from a source: a makerspace manual set of, say, 40 manuals x 30 pages = 1,200 pages; a student record of a few lines; a tool result of 2,000 tokens. Mark all as made up.

## Community
None verified. r/LLMDevs was tried; reddit refused the fetch, so it could not be checked. Say so plainly; do not recommend it as verified.

## Not found
- A verified, active community for agent builders.
- A source stating that per-step cost grows with history length on the context-windows page itself (the accumulation quote supports it; the pricing claim is inference).
