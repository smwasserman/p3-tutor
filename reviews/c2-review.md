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

**Run:** TODO

**My thoughts:**

TODO

**What changed:**

- Kind: TODO
- Files: TODO
- Why: TODO

## Major review

**Run:** bench/runs/c2-review/TODO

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

### Quiz

#### Difficulty

Rating: TODO

TODO

#### Coverage of the lesson's core

Rating: TODO

TODO

#### Wording and possible misreadings

Rating: TODO

TODO

#### Writing quality

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

### Feedback

#### Useful

Rating: TODO

TODO

#### Explains enough

Rating: TODO

TODO

#### Personalized to how I like things explained

Rating: TODO

TODO

### Compared with the previous step

TODO

### What the next step should fix

TODO
