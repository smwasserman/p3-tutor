# Components

One entry for every skill and every subagent you built, from `c1-skills` to `final`, including the ones you dropped, even one you took out again before any snapshot.
The heading is the skill's folder name or the subagent's `name` from its frontmatter, and `reviews/README.md` says what each field holds.
Replace the empty entry at the bottom with your first component, and copy it for each one after that.
Claude Code may fill in Kind, Step added, and With and without; Kept in final is yours, and with Kind it is all an entry needs.
Purpose and Review are yours too, and optional.

<!--
An example of a finished entry:

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: My c1 review found two quiz items that could be read two ways (q2 and q4) and one whose correct option repeated the stem; a reviewer with a fresh context reads the draft the way a learner will, which the quiz skill writing its own items cannot do, so it is a subagent and not a step in the skill.
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: Without it, q2 asked which design "is better" with no criterion; with it, every stem names its criterion and the reviewer's record shows two items flagged and fixed in one pass, for about 0.6M more tokens per quiz, which I think a quiz is worth, because a misread item teaches the wrong thing.
- Kept in final: yes
-->

### teach

- Kind: skill
- Step added: c1-skills
- Purpose: TODO
- With and without: reviews/c1-skills.md, Round 1 (without) and Round 2 (with); its closing, Round 2 (without) and Round 3 (with)
- Review: TODO
- Kept in final: yes, Rounds 1 and 2 of c1-skills removed leaked internal ids and added clear Claude Code instructions, raising length ratio from 0.62 in c0-baseline to 0.80.

### tutor

- Kind: skill
- Step added: c1-skills
- Purpose: TODO
- With and without: reviews/c1-skills.md, Round 3 (without) and Round 4 (with); its quiz-item help, Round 4 (without) and Round 5 (with); its general-terms help, Round 5 (without) and Round 6 (with)
- Review: TODO
- Kept in final: yes, splitting tutoring out in c1-skills Rounds 3 through 5 raised behavior met from 0.61 in c0-baseline to 0.67 while cutting tutor cost from 548.3k to 407.6k tokens.

### grade

- Kind: skill
- Step added: c1-skills
- Purpose: TODO
- With and without: reviews/c1-skills.md, Round 6 (without) and Round 7 (with)
- Review: TODO
- Kept in final: yes, Round 6 of c1-skills shortened feedback down to one sentence on correct answers while holding verdict agreement and misconception hit at 1.00.

### quiz

- Kind: skill
- Step added: c1-skills
- Purpose: TODO
- With and without: reviews/c1-skills.md, Round 7 (without) and the major review of the c1-skills full run (with)
- Review: TODO
- Kept in final: yes, Round 7 of c1-skills moved quizzes out of /teach, fixed q1 and q2 overlap, and kept key agreement at 1.00 with 0 ambiguous items in the c1-skills full run.

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: yes, Round 1 of c2-review balanced option lengths in q3 and turned q4 into a real short answer, and key agreement returned to 1.00 in the c3-split full run.

### grade-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 2 (without) and Round 3 (with)
- Review: TODO
- Kept in final: yes, Round 2 of c2-review removed leaked misconception ids from summaries, added missing reread pointers, and raised all three Feedback ratings to 5 in c2-review.

### lesson-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 3 (without) and the major review of the c2-review full run (with)
- Review: TODO
- Kept in final: yes, Round 3 of c2-review caught the missing TL;DR, undefined terms, and a training status contradiction, lifting judge level fit to 5 in the c2-review full run.

### lesson-planner

- Kind: subagent
- Step added: c3-split
- Purpose: TODO
- With and without: reviews/c3-split.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: yes, Round 1 of c3-split jumped length ratio from 0.70 to 0.92 and dropped teach tokens from 1.81M to 1.33M by budgeting sections before writing.

### lesson-writer

- Kind: subagent
- Step added: c3-split
- Purpose: TODO
- With and without: reviews/c3-split.md, Round 2 (without) and Round 3 (with)
- Review: TODO
- Kept in final: yes, Round 2 of c3-split pushed length ratio to 0.97 (4,376 words) in a clean drafting context and cut teach time from 8.5 to 7.1 minutes.

### source-researcher

- Kind: subagent
- Step added: c3-split
- Purpose: TODO
- With and without: reviews/c3-split.md, Round 3 (without) and the major review of the c3-split full run (with)
- Review: TODO
- Kept in final: yes, kept in final to verify sources and check a community link (LangChain Forum in c3-split Round 3), while being tested for removal in the final-minus-source-researcher ablation.

### record

- Kind: skill
- Step added: final
- Purpose: TODO
- With and without: reviews/final.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: yes, added in final Round 1 (bench/runs/_live/20261210-024814-agent-architecture-m30-r1) so one skill updates the knows and does not know yet sections of NOTES.md and writes structured learning records.
