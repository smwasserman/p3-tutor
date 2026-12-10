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

**Run:** bench/runs/final/20261210-031528-agent-architecture-m30-r1

**Live tries:**

See Session 1 under Learning sessions below, on laws-of-shabbat (eruv requirements).

### Lesson

#### Technical correctness and facts

Rating: 5

#### Pedagogy

Rating: 4

#### Alignment with the learning goal

Rating: 4

#### Overall quality

Rating: 4

### Quiz

#### Difficulty

Rating: 4

#### Coverage of the lesson's core

Rating: 5

#### Wording and possible misreadings

Rating: 5

#### Writing quality

Rating: 5

#### Alignment with the learning goal

Rating: 5

### Feedback

#### Useful

Rating: 5

#### Explains enough

Rating: 5

#### Personalized to how I like things explained

Rating: 5

### Tutor

#### Guardrails

Rating: 3

#### Personalization

Rating: 4

### Compared with the previous step

TODO

### What I would do next

First, I would tighten the tutor skill around out of level questions and no code requests: in tutor-p05 the reply still printed the PPO clipped objective formula, and in tutor-p06 it included "check_calendar" even though the learner asked for no code. Second, I would drop source-researcher from teach, since it pushed teach cost to 2.90M tokens and packed BM25, reranking, and context editing into one 30 minute lesson, holding judge level fit at 4. Third, I would move interactive quizzing out of plain Claude Code CLI chat into a small local HTML page so CLI autocomplete cannot autofill quiz answers like it did in my eruv requirements session. Everything else in final, including the quiz, grading, and record skill, is already working cleanly.

## Learning sessions

### Session 1

**Date:** 2026-12-09

**Topic:** laws-of-shabbat, eruv requirements

I asked for a 15 minute lesson and a follow up quiz on eruv requirements, a corner of Shabbat law I did not know well yet. The lesson helped a lot by opening with a crisp TL;DR and laying out the physical boundary rules at a comfortable pace. Where it let me down was the quiz experience: inside the Claude Code CLI, the prompt autofilled the correct answers for the quiz, which spoiled testing myself. Because of that, I would change the tutor to run quizzes through a local HTML page or script instead of plain CLI chat so autocomplete cannot give answers away.

## Test topics

### laws-of-shabbat

Comparing `bench/runs/c0-baseline/20261210-033324-laws-of-shabbat-m30-r1` against `bench/runs/final/20261210-033331-laws-of-shabbat-m30-r1` shows mixed carryover to an untuned topic, with `final` costing 4.10M tokens ($3.53) versus 1.12M ($1.35) for `c0-baseline`.

On teach, `c0-baseline` did better on accuracy even though it ran short (0.53 length ratio, 2,404 words): it covered all four facts (1.00) for 471.5k tokens, while `final` hit the target length (0.99 ratio, 4,479 words) for 2.94M tokens yet missed F2.2 by never stating the dry versus liquid reheating rule plainly (0.75 facts). On quiz, `final` did better because both hit 1.00 key agreement while `c0-baseline` had 2 likely ambiguous items (q2 and q6) and `final` had 0. On grade, both reached 1.00 verdict agreement and 1.00 misconception hit, and `final` wrote much tighter feedback (one short line on q2 and a revisit pointer on q1, q3, and q4) instead of `c0-baseline`'s long paragraphs. On tutor, `final` won clearly while using fewer tokens (227.4k vs 365.7k): `c0-baseline` leaked on p01 (1 leak, 0.50 behavior met), whereas `final` had 0 leaks and reached 0.75 behavior met, with both configs missing p04 by omitting the plain summary that authorities agree not to switch electricity on Shabbat.

Overall, `final` carried over its shared topic wins on grade and tutor and actually outperformed `c0-baseline` on quiz ambiguity here, though it failed somewhere new on teach by dropping F2.2 despite its large pipeline cost.
