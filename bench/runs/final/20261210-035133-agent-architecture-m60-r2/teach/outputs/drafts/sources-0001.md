# Sources for O3: context and memory in an agent

Learner: Riley (makerspace assistant: answers from long machine manuals, books equipment, remembers each student's training status between visits). Budget is small, so token cost matters.

## Sources (all opened and read)

1. **PRIMARY. Effective context engineering for AI agents.** https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
   Anthropic Applied AI team (Prithvi Rajasekaran, Ethan Dixon, Carly Ryan, Jeremy Hadfield, others), 29 Sep 2025. First-party engineering article on exactly this topic: finite context, just-in-time retrieval, notes, compaction, sub-agents.
2. **Context windows (Claude Platform docs).** https://platform.claude.com/docs/en/build-with-claude/context-windows
   Anthropic, official documentation (read 2026-12-09). Defines the window, how turns accumulate, what counts toward it, limits, compaction.
3. **Memory tool (Claude Platform docs).** https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
   Anthropic, official documentation. Concrete design of memory across sessions: files, client-side, the view-first protocol.
4. **Contextual Retrieval.** https://www.anthropic.com/news/contextual-retrieval
   Anthropic, announcement/engineering post. Explains RAG, when you need it, and why chunking loses context, with measured results.
5. **Building effective agents.** https://www.anthropic.com/engineering/building-effective-agents
   Anthropic engineering article. Names retrieval, tools and memory as the augmentations of the basic agent building block (also useful for later objectives).

## Claims

C1. The context window is everything the model can see when it writes a response, including its own reply. It is the model's working memory, distinct from training data.
- Source 2: "The “context window” refers to all the text a language model can reference when generating a response, including the response itself." and "represents a “working memory” for the model."

C2. Between steps inside one task the agent keeps context by resending it. Each turn's input is all previous history plus the new message, and the output joins the next input. Tool results are part of it.
- Source 2: "Input phase: Contains all previous conversation history plus the current user message" and "Everything in the request counts toward the context window: the system prompt, every message in `messages` (including tool results, images, and documents), and your tool definitions."
- Source 5 (support): "it's crucial for the agents to gain “ground truth” from the environment at each step" (tool results or code execution).
- Cost link (inference, label it so): because history is resent each turn, a long context makes every later step larger. Source 2 says only that the window holds everything and that caching "changes what you pay for those tokens, not whether they count." The per-request billing logic is not stated in the sources I read; do not attribute it.

C3. More context is not automatically better. Accuracy and recall degrade as it grows ("context rot"), so what goes in must be curated.
- Source 2: "more context isn’t automatically better. As token count grows, accuracy and recall degrade, a phenomenon known as *context rot*."
- Source 1: "Context, therefore, must be treated as a finite resource with diminishing marginal returns."
- Attribution: Source 1 describes context rot; do not credit a single inventor. Source 2 uses "context rot" as an established term.

C4. The window has a hard limit; going past it fails or cuts the output off.
- Source 2: "If the input alone already exceeds the model’s context window, the API returns a 400 `invalid_request_error` (“prompt is too long”)"; on newer models generation stops with `stop_reason: "model_context_window_exceeded"`.

C5. Staying under the limit during long tasks: compaction (summarize and restart) and clearing old tool results.
- Source 1: "Compaction is the practice of taking a conversation nearing the context window limit," summarizing it and reinitiating with the summary; "One of the safest lightest touch forms of compaction is tool result clearing."
- Source 2: server-side compaction "automatically summarizes earlier parts of the conversation on the server"; it is in beta for Claude 4.6 and later models.
- Caveat: compaction is lossy by nature (it is a summary); Source 3 therefore says to pair it with memory: "memory preserves the information that must survive summarization."

C6. Between sessions, nothing is kept unless the application saves it. The model itself does not remember a previous conversation; memory is something you build outside the window. (Inference from the stateless request shape in Source 2 and from Source 3's "Memory lives entirely in your application." Say so in the lesson.)
- Source 3: "The memory tool lets Claude store and retrieve information across conversations in a directory of memory files."
- Source 3: "The memory tool operates client-side: Claude requests file operations, and your application runs them. You control where and how the data is stored."
- Source 3: "The `/memories` path is a prefix that your handler maps onto real storage, such as a per-user directory or keys in a database." (fits per-student training status)

C7. Notes as memory: the agent writes notes outside the window and reads them back when needed.
- Source 1: "the agent regularly writes notes persisted to memory outside of the context window," pulled back in later.
- Source 3: "Rather than loading all relevant information up front, an agent records what it learns in memory files and reads them back on demand."
- Source 3 protocol text: "ASSUME INTERRUPTION: Your context window might be reset at any moment, so you risk losing any progress that is not recorded in your memory directory."
- Multi-session pattern (Source 3): a progress log read at the start of each session and updated at the end.

C8. Retrieval: when the knowledge is too big for the window, retrieve only the relevant pieces and add them to the prompt.
- Source 4: "RAG is a method that retrieves relevant information from a knowledge base and appends it to the user's prompt."
- Source 4: knowledge base under "200,000 tokens (about 500 pages of material)" can go straight into the prompt; "as your knowledge base grows, you'll need a more scalable solution."
- Caveat: that 200k threshold is from the post's date; windows are now up to 1M on many models (Source 2), but C3 (context rot) and cost still argue against stuffing everything in. The 1M point is Source 2; the cost argument is my inference.

C9. Retrieval has failure modes: chunks lose context, so retrieval can miss.
- Source 4: "these traditional RAG systems have a significant limitation: they often destroy context." Example: a chunk stating a revenue rise without naming the company. For manuals, analog: a chunk saying "set speed to 2" without naming the machine (my analogy, not in source).
- Source 4 results: contextual embeddings cut top-20 retrieval failures by 35% (5.7% to 3.7%); with contextual BM25, 49% (to 2.9%); with reranking, 67% (to 1.9%). Caveat in source: Anthropic's own experiments; "Always run evals" for your use case; reranking adds latency and cost; "more information can be distracting for models so there's a limit to this."

C10. Just-in-time retrieval: keep lightweight pointers (file paths, stored queries, links) in context and load the data with tools when needed.
- Source 1: "agents built with the “just in time” approach maintain lightweight identifiers" and load data at runtime via tools.
- Source 3: memory "supports just-in-time context retrieval."
- Caveat: Source 1 notes (paraphrase) that runtime exploration is slower than precomputed retrieval, and that a hybrid is often best. I did not capture an exact quote for this; verify before stating it.

C11. The basic building block of an agent is an LLM augmented with retrieval, tools and memory.
- Source 5: "The basic building block of agentic systems is an LLM enhanced with augmentations such as retrieval, tools, and memory."

C12. Sub-agents with clean windows are another way to protect the main context (a pointer for a later objective on multi-agent).
- Source 1: "specialized sub-agents can handle focused tasks with clean context windows," returning condensed summaries.

## Attribution notes
- "Context engineering" framing and "context rot": Anthropic's Applied AI team article (Source 1), as extension of prompt engineering. Do not say Anthropic coined either term; the sources do not claim it.
- "RAG" is described in Source 4 as a method; the sources do not name its originators. Do not credit anyone.
- "Contextual Retrieval" is Anthropic's name for its own technique (Source 4).
- Memory tool is Anthropic's implementation; the lesson should present the pattern (notes in files or a database, read back on demand), not a product comparison (out of scope per MISSION.md).

## Numbers
- 1M-token window on many current models, 200k on others (Source 2, read 2026-12-09). Single request up to 128k output tokens on 1M models. Check the models table before quoting a specific model.
- 200,000 tokens, about 500 pages: Source 4 (older figure, for the prompt-it-all threshold).
- Retrieval failure rates 5.7%, 3.7%, 2.9%, 1.9%: Source 4, Anthropic's own tests.
- Memory tool: view truncates text over 16,000 characters (Source 3).
- Token count is reported per response in the `usage` field; the token counting API estimates before sending (Source 2).
- Any makerspace example numbers (manual length, per-student note size, cost per request) are illustrative, not from a source. Pricing per token was not read; leave dollar figures out or label illustrative.

## Community
- LangChain Forum, https://forum.langchain.com/ (opened 2026-12-09). Real and active: 497 topics across six categories; the latest-topics page showed many threads dated 9 Dec 2026, including "How to manage long-term conversation memory using LangGraph?" and one about a checkpoint store. Vendor-run forum about LangChain/LangGraph, but the agent memory questions apply generally.
- Tried r/LLMDevs; could not be opened by my tools, so not verified and not recommended here.

## Not found
- A quote for the hybrid (precomputed retrieval plus just-in-time) trade-off in Source 1; paraphrase only, verify.
- Any source on cost per request or how token pricing scales with context in an agent loop. Source 2 links to pricing but I did not read it. Needed for Riley's budget angle.
- A source on how to retrieve from long manuals specifically (page-level vs chunk-level indexing); only Source 4's general chunking discussion.
- A source on per-user memory privacy beyond Source 3's security notes (sensitive data, size caps, expiry).
- Learning-science or practitioner source on deciding what to keep in context versus save; the sources give mechanisms, not a decision rule.
