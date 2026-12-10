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

**Run:** TODO

**My thoughts:**

TODO

**What changed:**

- Kind: TODO
- Files: TODO
- Why: TODO

## Major review

**Run:** bench/runs/c3-split/TODO

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: TODO

TODO

#### Pedagogy

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

#### Overall quality

Rating: TODO

TODO

### Compared with the previous step

TODO

### What the next step should fix

TODO
