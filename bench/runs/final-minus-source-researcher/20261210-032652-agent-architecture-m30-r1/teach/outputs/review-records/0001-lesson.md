# Review record: lesson 0001-context-and-memory

Passes run: 2 (plus my own check of the writer's three self-reported issues before pass 1).

## Writer-reported issues (fixed before review)
- Figure 1 caption said "small" for the largest item and made an unsourced claim: reworded.
- "A short word is often one token": removed (unsourced).
- Unsourced reason for tool result clearing being the lightest touch: removed.

## Pass 1 (FINDINGS: 20)
- A1 (400 error wording): fixed, now "if the input alone is over the window".
- A1 (context definition vs window): fixed, context now includes what the model writes.
- A1 (Figures 1 and 2 mismatch): fixed, Figure 1 relabelled as one whole exchange.
- B5 (RAG used before definition): fixed, definition moved earlier. "session" defined in the TL;DR bullet. "meaning search" defined in step 2. Tool-result and tool-definition terms left, since the warm-up recalls earlier lessons.
- B6 (hidden answer for the summary prompt): added.
- C9/C10 (safety and path-traversal detail; BM25, Contextual Retrieval beyond objective): path example removed, safety shortened. BM25 and Contextual Retrieval kept short; they answer the mission's "find the right page in a long manual".
- C10 (vendor product): not changed beyond the existing caveat that the memory tool is one implementation; the sources are the vendor's own docs.
- D13 (quiz 0002 must exist): written with this lesson.
- D14 (kicker, contents title, step 4 contents): fixed. "More tokens means more cost" softened with the section 3 inference.
- Section 12 length (about 5,000 words): kept; within 0.6 to 1.5 times.

## Pass 2 (FINDINGS: 20)
- A1 (1M windows vs "500 pages cannot fit"): fixed in section 6 and the misconception box.
- A1 (RAG "four steps"): fixed to three preparation steps plus the question-time step.
- A1 (prompt caching): sentence added to the section 3 caveat.
- B5 (clearing used before defined; BM25 named in the options; memory in the TL;DR): "never trimmed" wording and BM25 in options fixed; the TL;DR already defines memory in plain words.
- B8 (workspace leak, tutor notes file): removed.
- C9 (sub-agent aside; community filler): sub-agent aside removed; community line shortened.
- C10 (pseudo-code label): fixed. Pipeline steps and BM25 kept as the mission needs them.
- D14 ("Take the request you traced before", "three tool definitions", booking call): all fixed.
- Not changed: moving the TL;DR above the lead and mission box (the lead states the win first, as LESSONS.md asks); a second practice check in section 6; length trimming (within the band).

Final FINDINGS count reported by the last review: 20. About half were fixed after it, and the lesson was not reviewed a third time.
