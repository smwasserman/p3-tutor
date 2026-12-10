# Review record: lesson 0001 (context and memory, O3, 60 minutes)

Passes run: 2 (the limit). Final `FINDINGS` count: 24 on the second pass (33 on the first).

## Pass 1 (33 findings)

Fixed:
- A1 privacy claim wrong: rewrote with the memory docs' three security points (sensitive data, size caps, expiry); updated the matching "Your turn" answer.
- A1 "assume interruption" misdescribed: now says the API adds the instruction when the memory tool is on.
- A1 hybrid retrieval: replaced the hedged paraphrase with the two quotes from the article.
- A1 Figure 1: the 40-token bar set to 8 wide so the scale caption holds.
- A1 context limit definition: now separates "input too long" from "reply runs past the limit".
- A2 "competes for attention" and "only lever" wording: softened.
- B4 TL;DR moved to the top, under the title.
- B5 terms: ground truth, prompt, knowledge base order, "top 20" glossed.
- B6 "Your turn" on limits now answers what it asks; summary has a model answer; notes section has a written, read-back and wrong-note trace.
- B7 CS analogy added to the TL;DR, with where it breaks.
- B8 first-person drafting notes removed from learner text.
- C9/C10 trimmed: sub-agent aside, usage field, 400 error, 16,000-character limit, `/memories` prefix, BM25 and reranking, server-side compaction beta.
- D13 header objective wording aligned. D14 token numbers made consistent between Figure 1 and the worked example; cost inference repeated less.
- Retrieve check: correct option moved from first position.

Not done:
- C11 pricing-page citation: no pricing page was read in this session, so the cost link stays a labelled inference.
- A "Show the answer" fold duplicating click feedback: harmless, kept.

## Pass 2 (24 findings)

Fixed: RAM analogy replaced (the window is rebuilt every call); 1.9% figure no longer attributed to "further search steps"; page counts made consistent (1,000 pages for ten 40,000-token manuals); token definition grammar; "two terms are new" wording; step versus turn noted; LangChain claim softened; sub-agents glossed; correct-answer positions varied in two more checks.

Not done, with reasons:
- The quiz number appears in the closing. Quiz 0002 is written in the same pass.
- Reviewer 9/10: further trimming of the stats paragraph, the just-in-time section, the privacy paragraph and Anthropic-specific wording. Kept; the lesson is 60 minutes and these serve the Riley's retrieval design, and the sourced facts are accurate.
- Several "A common mix-up" boxes: kept; each ties to a different misconception.
- Option lengths and the remaining positions of correct answers: only partly equalised.
