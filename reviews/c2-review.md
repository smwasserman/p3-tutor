# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/_live/20261210-000821-agent-architecture-m30-r1 (quiz)

**My thoughts:**

A few things from my c1-skills checklist showed up again in this quiz.
In q4, the stem says "The model never chooses tools or steps itself", which gives away option d.
In q6, option a is noticeably longer than b, c, and d and uses "all depend on what turns up", so it stands out as the right answer.
Also q1, q2, q3, and q5 all use the same booking example, and q5 asks for a one-word "code" or "prompt" guess instead of a real short answer.
I want to add a quiz reviewer subagent that catches stems giving away the rule, correct options standing out by length or phrasing, and repeated examples across items.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md
- Why: The quiz skill still let through a stem that states the deciding rule (q4), a correct option that stands out by length (q6 a), one example reused across q1, q2, q3 and q5, and a two-word pick posing as a short answer (q5), so a quiz-reviewer subagent with a fresh context now checks every draft against a checklist built from those findings and my c1-skills review, and the quiz skill drafts in drafts/, revises on its findings for at most two passes, then writes quizzes/ and keys/ once and a record in review-records/.

### Round 2

**Run:** bench/runs/_live/20261210-001637-agent-architecture-m30-r1 (quiz, grade-s1)

**My thoughts:**

The quiz reviewer definitely helped. Option lengths are balanced now, the stems stopped giving away the answers, and q4 actually asks for a short explanation instead of a single word guess. The scenarios feel more varied too. My only complaint is that it flagged 24 items on both passes and made up ids M7 through M10, which drove up the token cost.

Next I want a grade reviewer subagent. On submission s1, the summary leaked internal ids ("(M4)" and "(M3)") right to the student. On top of that, q4, q5, and q6 were all missing a reread pointer even though none of them were fully correct.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grade-reviewer.md, tutor/.claude/skills/grade/SKILL.md
- Why: The grade summary leaked "(M4)" and "(M3)" and the wrong or partial items q4, q5 and q6 had no reread pointer, so a grade-reviewer subagent that reads PREFERENCES.md now checks every draft for verdicts, real misconception ids, no ids in learner-facing text, a reread pointer on every wrong or partial item, length and fit, and the grade skill drafts in drafts/, revises on its findings for at most two passes, then writes grades/ once and a record in review-records/.

### Round 3

**Run:** bench/runs/_live/20261210-003557-agent-architecture-m30-r1 (grade-s1, teach)

**My thoughts:**

The grade reviewer worked well. Both problems from Round 2 are gone: the summary stopped leaking internal ids, and every wrong or partial item now ends with a reread pointer. The reviewer only needed two passes to reach zero findings, though q6 still ran slightly long at 49 words.

Next I want to add a lesson reviewer subagent. Looking at this teach run, the lesson left out the TL;DR at the start even though PREFERENCES.md asks for one. It also dropped in "BM25" without defining it, brought up "/memories" path validation details that go past what a beginner needs, and came in near the short end at a 0.67 length ratio. A lesson reviewer should check for the TL;DR, undefined terms, beginner level fit, and target length before finishing.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: The lesson had no TL;DR though PREFERENCES.md asks for one, used "BM25" undefined, went into "/memories" details past a beginner, and came in at a 0.67 length ratio, so one lesson-reviewer subagent now checks every draft in four separate sections (correctness and facts against sources, pedagogy including the TL;DR and undefined terms, alignment including level fit, and overall quality including length), and the teach skill drafts in drafts/, revises on its findings for at most two passes, then writes lessons/ once and a record in review-records/.

## Major review

**Run:** bench/runs/c2-review/20261210-010337-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 5

All six O3 facts are accurate with zero misconceptions and zero dead links, and the reviewer fixed a contradiction about where training status lives.

#### Pedagogy

Rating: 5

The lesson reviewer caught the missing TL;DR at the start, defined terms like compaction and attention budget before use, and tightened the practice exercise.

#### Alignment with the learning goal

Rating: 5

Judge level fit rose to 5 after the reviewer trimmed extra API details and kept the whole lesson grounded in the makerspace assistant.

#### Overall quality

Rating: 4

The finished lesson reads well, though length ratio dipped from 0.80 to 0.70 and two review passes pushed teach cost up to 1.81M tokens.

### Quiz

#### Difficulty

Rating: 4

Mixes three multiple choice items, one numeric budget question, and two short answers at a solid level, even though q4 tripped one solver on arithmetic.

#### Coverage of the lesson's core

Rating: 5

Covers every major O4 angle across q1 through q6, from control flow and loops to cost, mandatory checks, and hybrid designs.

#### Wording and possible misreadings

Rating: 3

Option lengths in q3 are now balanced, which fixes my c1-skills complaint, but pass 1 turned q2 option c into the only "A workflow" choice after rewriting option d as "An agent".

#### Writing quality

Rating: 4

The stems and key rationales are clear, and q5 and q6 are fair short answers, yet the reviewer still flagged 21 items on pass 2 without catching the imbalance it created in q2.

#### Alignment with the learning goal

Rating: 5

Every item tests O4 directly and stays tied to the makerspace assistant mission.

### Feedback

#### Useful

Rating: 5

Every wrong and partial item across s1 and s2 now includes a reread or revisit pointer, and the reviewer caught a bad pointer in s1 q6 plus nonexistent section names in s2.

#### Explains enough

Rating: 5

Each wrong or partial reply names what worked, what went wrong, and why, catching every true misconception while the reviewer removed a summary contradiction in s2.

#### Personalized to how I like things explained

Rating: 5

Correct items stay to a single direct line, summaries no longer leak internal ids, and the tone matches PREFERENCES.md without fluff.

### Compared with the previous step

TODO

### What the next step should fix

The lesson and grade reviewers fixed the issues from my c1-skills review, including missing reread pointers in s1 q5 and s2 q4, leaked ids, and extra API noise in the lesson. However, revising a whole lesson inside one long context pushed teach cost from 749k to 1.81M tokens while length ratio dropped to 0.70 and pass 2 still listed 18 findings. Splitting teach across subagents in c3-split should keep each step focused so the lesson hits its target length without burning that many tokens. On the quiz side, q2 ended up with option c as the only "A workflow" answer after pass 1 changed option d to "An agent", so the quiz reviewer needs a tighter checklist that stops flagging 20 items a pass and avoids breaking option balance.
