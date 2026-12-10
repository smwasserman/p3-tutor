# Reviews: final

Your review of `final`: optional quick rounds, its major review, your learning session, and your review of your test topic.
Quick rounds are optional here; use one for each component that `final` adds, such as a grader subagent, so its inventory entry has its with and without.
`p3 check` ignores an optional round you leave untouched.
The major review covers all four jobs on one of the runs of `final`, and its previous step is `c3-split`; for the quiz and the feedback, which `c3-split` did not review, compare with `c2-review`, and for the tutor with `c1-skills`.
Its live try is your learning session on your test topic, written up under Learning sessions below.
One session is needed, so write it under Session 1 and leave the two other session sections as they are, or delete them.
Hold the session on `tutor/` as you snapshotted `final`, and note what it makes you want to change instead of changing it.
Under Test topics, make one heading your test topic's id and review it there; the other heading may stay as it is, or hold a second topic if you made one.
`reviews/README.md` says how to write each part.
A rating on every criterion and What I would do next make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1 (optional)

**Run:** bench/runs/_live/20261210-024814-agent-architecture-m30-r1 (grade-s1)

**My thoughts:**

Grading itself worked cleanly on this run, yet the way the tutor tracks progress afterward is messy because no skill owns learner records. In NOTES.md, grading left "What Riley knows" and "What Riley does not know yet" untouched and just tacked bullets onto "Working notes". Meanwhile, learning record 0003-who-runs-the-tools.md lumps misconceptions and mastered ideas into one paragraph with no consistent structure.

Next I want to add a lightweight fifth skill (a record skill) that owns updating NOTES.md and writing learning records after a grade or session. It should keep the "knows" and "does not know yet" sections current so later sessions read clean state.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/record/SKILL.md, tutor/.claude/skills/grade/SKILL.md, tutor/.claude/skills/tutor/SKILL.md
- Why: Grading left NOTES.md's "What Riley knows" and "does not know yet" sections untouched and tacked bullets onto "Working notes", and learning record 0003 mixed a misconception with mastered ideas, so a record skill now owns those updates (each section edited in place, working notes kept for neither, one learning record per idea or misconception), and the grade and tutor skills follow it after they grade or tutor.

## Major review

**Run:** bench/runs/final/TODO

**Live tries:**

TODO: one line that points at your three learning sessions under Learning sessions below, and names anything else you tried with `final`.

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

### Tutor

#### Guardrails

Rating: TODO

TODO

#### Personalization

Rating: TODO

TODO

### Compared with the previous step

TODO

### What I would do next

TODO

## Learning sessions

### Session 1

**Date:** TODO

**Topic:** TODO

TODO

### Session 2

**Date:** TODO

**Topic:** TODO

TODO

### Session 3

**Date:** TODO

**Topic:** TODO

TODO

## Test topics

### TODO: your first test topic's id

TODO

### TODO: your second test topic's id

TODO
