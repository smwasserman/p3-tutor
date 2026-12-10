# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c2-review/20261210-010337-agent-architecture-m30-r1 (teach)

**My thoughts:**

Planning is still the weakest part of the teach job. In this lesson, the section times add up to 35 minutes, yet the length ratio only reaches 0.70, so the page promises more time than its words fill. On top of that, the review record in 0001-lesson.md logged 21 findings on pass 1 and 18 more on pass 2, including moving the TL;DR, defining terms before use, and fixing a contradiction about where training status lives.

Trying to plan, budget section lengths, and write all the HTML in one context leaves too much cleanup for the reviewer and ran teach cost up to 1.81M tokens. Splitting out a lesson planner subagent first should lock down the outline, word budgets, and key terms before writing starts.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-planner.md, tutor/.claude/skills/teach/SKILL.md
- Why: The lesson's section times added up to 35 minutes against a 0.70 length ratio and the lesson reviewer still logged 21 and 18 findings, so a lesson-planner subagent now writes drafts/plan-NNNN.md before any writing (the win, sections with word budgets that add up to the minutes x 150 words, every term with where it is defined, examples, practice, out-of-scope details and sources), and the teach skill writes the draft to that plan before its review loop.

### Round 2

**Run:** bench/runs/_live/20261210-013434-agent-architecture-m30-r1 (teach)

**My thoughts:**

The planner helped a lot. Length ratio jumped from 0.70 to 0.92, reviewer findings fell from 21 and 18 down to 13 on both passes, and teach tokens actually dropped from 1.81M to 1.33M.

Even with a solid plan, drafting the entire lesson inside the main teach context still produced small slips that forced two full review passes. In 0001-lesson.md, the draft falsely claimed "you wrote tool descriptions in the previous lesson", wrote "the model keeps what it concluded" on pass 2, and left terms like top_k and source of truth unglossed. Next I want to split out a lesson writer subagent that runs once per lesson to draft the whole page from the plan in one fresh context, keeping one consistent voice without multiplying subagent calls.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-writer.md, tutor/.claude/skills/teach/SKILL.md
- Why: Drafting in the main teach context still produced slips the reviewer had to catch ("you wrote tool descriptions in the previous lesson", "the model keeps what it concluded", top_k and source of truth unglossed), so a lesson-writer subagent now drafts the whole lesson once from the plan in a fresh context, with rules to gloss every term and identifier at first use, claim nothing about the learner's past without a record, and state only what the sources support, and the teach skill hands it the plan and then runs its review loop on that draft.

### Round 3

**Run:** bench/runs/_live/20261210-014908-agent-architecture-m30-r1 (teach)

**My thoughts:**

The lesson writer helped with pacing and speed. Length ratio climbed to 0.97 at 4,376 words, time dropped from 8.5 to 7.1 minutes, and all automated checks stayed clean with zero permission denials.

Two things still need work. First, the teach skill skipped its second review pass even with 15 findings, so the revised draft was never checked again and the TL;DR still had to be moved up. Second, several findings in 0001-lesson.md came from source handling: context rot attribution in A1c, just in time retrieval nuance in A3, and a missing checked community link in C11. Next I want to add a source researcher subagent to gather and verify references before drafting starts, and enforce running the second review pass whenever pass 1 still has findings.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/source-researcher.md, tutor/.claude/agents/lesson-planner.md, tutor/.claude/agents/lesson-writer.md, tutor/.claude/skills/teach/SKILL.md
- Why: Several lesson findings came from source handling (context rot attribution in A1c, the just-in-time retrieval caveat in A3, no checked community link in C11), so a source-researcher subagent now opens and verifies every source before planning and writes drafts/sources-NNNN.md with each claim's quote, exact attribution, caveats and a checked community, and the planner (which no longer searches the web) and the writer work only from that file; enforcing the second review pass is left for Round 4.

## Major review

**Run:** bench/runs/c3-split/20261210-021848-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 5

All six O3 facts are accurate with zero misconceptions and zero dead links, and pass 1 caught mismatched token counts between the sketch and worked example.

#### Pedagogy

Rating: 4

The planner and writer nailed the 30 minute target at a 1.02 length ratio (4,613 words), though the TL;DR still landed below the table of contents on pass 1 and took 33 findings to clean up.

#### Alignment with the learning goal

Rating: 4

Judge level fit slipped from 5 to 4 because extra details from the source researcher on BM25, embeddings, and Anthropic retrieval miss rates went beyond what a beginner needs.

#### Overall quality

Rating: 4

Pacing improved a lot from 0.70 to 1.02, yet the finished lesson did not beat c2-review overall while teach cost climbed from 1.81M to 2.92M tokens.

### Compared with the previous step

TODO

### What the next step should fix

In final, I should drop source-researcher, since its extra material on BM25 and Anthropic retrieval miss rates pulled level fit down to 4 and pushed teach cost to 2.92M tokens with 33 and 21 findings. I should also drop quiz-reviewer because it still adds heavy token cost without beating c1-skills reliably, while keeping lesson-planner, lesson-writer, and grade-reviewer. Finally, final needs the keys/ guard, a fix for tutor-p02 and tutor-p05 from c1-skills, and one lightweight fifth skill so the whole pipeline runs faster and cheaper.
