# Review record: lesson 0001 (context and memory)

Passes run: 2. Final reviewer count: FINDINGS: 18 (the second pass; the first pass reported 21).

## Pass 1 (21 findings), what changed
- A1 (clearing "keeps a note", unsupported; "most requests are short"; figure 1 text overflow; caption "line"): removed the claim, made the length claim conditional, redrew figure 1 with labels above the bars and a real dashed line, fixed the caption.
- B4 (TL;DR not first): moved under the lead.
- B5 (undefined terms): defined system prompt, tool definitions, recall, attention budget, fixed prompt, clearing and compaction before the table; cut prompt caching and the stop-reason aside.
- B6 (practice and option positions): rewrote the practice task with four labelled parts and one definite answer each; varied the correct option positions.
- B7, B8: cut the cooking aside and the process line about communities.
- C9, C10, 14 (vendor and API detail; training status contradiction): trimmed the memory-tool and API detail; training status is now a database lookup everywhere (text, figure 2, table, worked example), with the reason stated.

## Pass 2 (18 findings), what changed
- A1: added one sentence on prompt caching; said the search tool is one form of just-in-time loading; stated the assumption that training records are in a database or spreadsheet.
- B5: added a TL;DR gloss of context window; expanded PPE to "protective equipment"; defined session and source of truth; added a token scale line.
- B8: dropped the lesson number from the kicker.
- C9, C10: shortened the memory-tool mention; cut the "docs list both" sentence; defined the pieces a manual is cut into.
- D14: labelled figure 1 as an illustration of shape only; removed duplicate dfn tags; linked the cost example to retrieval's smaller results.

## Not changed
- B6: a second practice check for compaction and "return less" in the between-steps section. Reason: the budget is near 30 minutes already; the quiz covers the ideas instead.
- D12: adding a token-cost comparison for retrieval. Reason: time; the lesson estimates about 4,000 words, inside the allowed range.
