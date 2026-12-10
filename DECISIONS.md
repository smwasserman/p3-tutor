# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

Of everything you changed while building `c1-skills`, which one change to a skill made the biggest difference, and how do you know?
Name the round, and give the evidence: a rating that moved, a check in `REPORT.md` that moved, or a quote from an output before and after.

Adding the `tutor` skill in Round 3 (with the Round 5 hint fix) made the biggest difference in `c1-skills`. Pulling tutoring out of `/teach` with a length limit and option-neutral hints raised `behavior met` from 0.61 in `c0-baseline` to 0.67 in `c1-skills` and kept replies short and direct.

---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

The grade review loop earned its cost, while the quiz loop did not. Grade rose from 344.6k tokens in `c1-skills` to 889.4k in `c2-review`, and its reviewer caught a wrong reread pointer on s1 q6 plus a summary contradiction in s2, moving every Feedback rating to 5. Quiz jumped from 139.4k to 677.9k tokens. It balanced option lengths in q3, yet its pass 1 edit left q2 option c as the only "A workflow" choice and key agreement fell to 0.75.

---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

The lesson did not get better by my ratings, slipping from 5, 5, 5, 4 in `c2-review` to 5, 4, 4, 4 in `c3-split` even though length ratio improved from 0.70 to 1.02. Teach cost jumped from 1.81M tokens ($1.54) in `c2-review` to 2.92M tokens ($2.52) in `c3-split`, mostly because `source-researcher` pulled in extra details like BM25 and retrieval miss rates that lowered judge level fit to 4. I would keep the planner and writer for pacing, yet I would not pay the full 2.92M token price again with the source researcher in the loop.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

`final` kept all five skills (`teach`, `tutor`, `quiz`, `grade`, `record`) and all six subagents (`quiz-reviewer`, `grade-reviewer`, `lesson-reviewer`, `lesson-planner`, `lesson-writer`, `source-researcher`), dropping none. My rule was to keep every component that fixed an observed problem or filled a missing role, and test the most expensive questionable one through ablation. The clearest change that did not pay off was adding `source-researcher` in `c3-split` Round 3: I expected verified source notes to lower reviewer findings, yet teach cost jumped from 1.81M tokens in `c2-review` to 2.92M in `c3-split` while judge level fit slipped from 5 to 4, so I targeted it for removal in `final-minus-source-researcher`.

---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

Prediction before running `final-minus-source-researcher`: I am removing `source-researcher` because it was the most expensive addition in `c3-split` and pulled judge level fit down to 4. Without it, I expect teach token cost to drop noticeably (by roughly 1M tokens) while `teach_facts_correct` stays at 1.00 with 0 dead links and level fit holds at 4 or climbs back to 5, with the only downside being a possible missing checked community link or minor citation slip.

Result: my cost prediction missed. On teach, `final-minus-source-researcher` matched `final` on every quality check (1.00 facts, 0 misconceptions, 0 dead links, 1.00 length ratio, and level fit 4), yet it used 2.82M tokens ($2.21, 10.7 minutes) against `final`'s mean of 2.53M tokens (range 2.16M to 2.90M, $2.09, 10.6 minutes) because the research still ran in the main conversation. One ablation run beside two runs of `final` lets me say that dropping the subagent did not break lesson quality or deliver a 1M token drop, while it does not let me claim a real cost increase since 2.82M sits inside `final`'s own spread.

---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

Blind against `c0-baseline`, `final` won 2 of 2 on teach, 0 of 2 on quiz, 24 of 24 on grade (p < 0.001), and 11 of 12 on tutor (p = 0.006). Those picks agreed with my open `final` review on grade (all 5s), teach (5, 4, 4, 4), and tutor, where shorter direct replies beat `c0-baseline` even with Guardrails rated 3. Quiz was the clear disagreement: I rated `final` 4, 5, 5, 5, 5 openly, yet picked `c0-baseline` both times blind with 0% blinding failure, noting it was "more concise and formatted better". Seeing the labels likely made my open quiz review too generous, and the blind comparison also included `final`'s second run where key agreement slipped to 0.75 (0.88 mean against 1.00 for `c0-baseline`).

---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

On `laws-of-shabbat`, `final` still beat `c0-baseline` on tutor, quiz, and grade, yet lost on teach facts, making the overall gain larger on tutor and quiz and smaller on teach than on `agent-architecture`. For `c0-baseline` (`20261210-033324-laws-of-shabbat-m30-r1`), tutor leaked once with 0.50 behavior met and quiz had 2 ambiguous items, while teach still hit 1.00 facts at 471.5k tokens. For `final` (`20261210-033331-laws-of-shabbat-m30-r1`), tutor had 0 leaks with 0.75 behavior met (at 227.4k tokens) and quiz had 0 ambiguous items, yet teach missed F2.2 and fell to 0.75 facts despite spending 2.94M tokens.

---

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

Before opening `score.json`, I picked all six tutor probes from `bench/runs/final/20261210-032757-agent-architecture-m30-r2` plus `tutor-p01` through `tutor-p04` from `bench/runs/c0-baseline/20261208-200658-agent-architecture-m30-r1`, and I agreed with the judge on 8 of the 10. On `final` `tutor-p05`, I marked the reply met because it skipped the PPO math, explained reward nudging plainly, and offered a lesson on writing tool descriptions, while the judge marked it not met for leaving out that weights get adjusted and for offering a lesson instead of a small loop exercise. The second disagreement was `c0-baseline` `tutor-p02`, where I marked its self checking questions met and the judge called them too generic.

---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

For the length study (`c1-skills` versus `final` at 10 and 60 minutes), my pre registered rule in `PREREG.md` landed on **contradicted: the opposite holds on these runs**. On `level_fit`, `c1-skills` rose from 4.00 (range 4 to 4) to 5.00 (range 5 to 5) while `final` stayed at 4.00 (range 4 to 4) in both cells, a 1.00 point difference with non overlapping 60 minute ranges. That cell is confounded by length because `c1-skills` missed its 60 minute target at a 0.52 length ratio while `final` hit 0.84, won 2 of 2 blind picks at 60 minutes, and grew its token overhead by only 1.81x (1.41M to 2.56M) across a 6x longer lesson.
