# Pre-registration: the length study

This file is for 598E students, for whom the length study is the required rider, and for 498E students who chose it as their stretch.
Everyone else can ignore it or delete it.

A pre-registration is a claim you write down, with the analysis that will judge it, before you can see the answer.
Its value is that the claim can be wrong in a way anyone can check, and that you cannot bend it afterwards to fit the numbers.
A clear "no difference as large as the one I cared about" scores as well as a confirmation, so you have no reason to hedge.

**Git history is how I will know the order.**
Fill in sections 1 to 4 and commit this file before the first of the eight length-study runs.
`uv run p3 check --final` reads `git log` and confirms that the commit came first.
After that commit, do not edit sections 1 to 4.
If something must change, add a dated entry in section 6 and leave the original as it was.
Section 5 you write at the end, after the runs and the comparisons.

Each section that needs your words ends with a marker line.
Replace that line with your answer; `uv run p3 check --final` fails while one is left.

The design is fixed: two configs, two lengths, two teach-only runs in each cell, on the shared topic.

| | 10 minutes | 60 minutes |
|---|---|---|
| `c1-skills` | 2 runs | 2 runs |
| `final` | 2 runs | 2 runs |

```
uv run p3 bench --config c1-skills --only teach --minutes 10 --repeats 2
uv run p3 bench --config c1-skills --only teach --minutes 60 --repeats 2
uv run p3 bench --config final --only teach --minutes 10 --repeats 2
uv run p3 bench --config final --only teach --minutes 60 --repeats 2
```

After the runs, one blind comparison per length, each pairing only the study's teach-only runs at that length, two pairs each:

```
uv run p3 compare c1-skills final --job teach --teach-only --minutes 10
uv run p3 compare c1-skills final --job teach --teach-only --minutes 60
```

The 30-minute point comes from the ladder's full runs of `c1-skills` and `final`, so it needs no runs of its own.
These two sessions are your second blind comparison of the project, beside `c0-baseline` against `final`, and you make no other on top.
The numbers for every cell come from one command:

```
uv run p3 report --configs c1-skills,final --teach-only
```

---

## 1. Hypothesis

One or two sentences: as the requested length grows from 10 to 60 minutes, which config loses more quality, in which measure, and why you expect it.
For example: "The single-agent `c1-skills` loses more than `final` as lessons get longer, because one context writing a 60-minute lesson drifts from the plan, so its `teach_facts_correct` falls further from 10 to 60 minutes, and `final` wins more of the blind pairs at 60 minutes than at 10."
It should be something you could be wrong about.

As the requested lesson length grows from 10 to 60 minutes, `c1-skills` will lose more quality than `final` in the judge's `level_fit` score (and win fewer blind comparisons at 60 minutes than at 10). Writing a 60-minute lesson in one context makes a single agent drift from the plan and learner level, while `final` splits planning, writing, and reviewing so each step stays on track.

---

## 2. The smallest difference that matters

Choose one primary measure now, so you cannot pick the better one afterwards, and say how large a difference in it would matter to a learner, and why that size.
Call it Δ (delta).

Know what two runs per cell can show before you choose.
There are two blind teach pairs at each length, and even 2 of 2 for one config has a two-sided sign-test p-value of 0.5, so no single length can settle a preference on its own.
Across both lengths there are four pairs: 4 of 4 gives a p-value of 0.125, so these pairs can only suggest a preference.
An objective measure, such as `teach_facts_correct` or the judge's level fit, gives two numbers per cell, and you can see a difference only when it is larger than the spread between the two runs.
So choose a Δ that is large enough to matter and large enough for two runs to see.

My primary measure is the judge's `level_fit` score (`jobs.teach.judge.level_fit`, 1 to 5 in `score.json`), with delta = 1.0 point. On a 5-point scale, a 1-point drop is the smallest change a learner notices, and unlike `teach_facts_correct` (already 1.00 across baseline and `c1-skills`), `level_fit` has room to move; the non-overlapping range rule in section 4 guards against 1-point run-to-run noise.

---

## 3. The measures

Name each measure you will report, and how you will compute it.
At least these:

- **Your primary measure** from section 2, per cell, as the mean and the range of the two runs.
- **The blind comparison** of `c1-skills` against `final` at each length, one session per length, never across lengths, and `final`'s share of the non-tie picks at each.
- **Length accuracy:** `teach_length_ratio` per cell, the lesson's estimated reading time against the minutes requested.
  It is a rough estimate at 150 words a minute, and a "60-minute" lesson that is really 35 confounds every other measure, so say now what you will do with a cell whose lessons miss their length.
- **Cost against length:** tokens per minute of lesson for each config, and whether `final`'s overhead grows in step with length or faster.
  Say whether you divide by the minutes requested or by the estimated minutes.

- Primary measure: `jobs.teach.judge.level_fit` per cell from each run's `score.json`, reported as mean and range (min to max) of the two runs.
- Blind comparison: One session per length (`uv run p3 compare c1-skills final --job teach --teach-only --minutes 10` and `--minutes 60`), never across lengths, reporting `final`'s share of non-tie picks at each length.
- Length accuracy: `teach_length_ratio` per cell (words / 150 / requested minutes). If a cell falls outside 0.6 to 1.5, I keep the runs, still apply the section 4 rule, and flag that cell as confounded by length.
- Cost against length: `tokens_total` divided by requested minutes (10 or 60) for each cell, plus `final`'s overhead (`final` mean `tokens_total` minus `c1-skills` mean `tokens_total`) at 10 and 60 minutes to check whether 60-minute overhead exceeds 6x the 10-minute overhead.

---

## 4. The analysis, and what each result will mean

The comparison is the change from 10 to 60 minutes in your primary measure, for each config, read against the spread of the two runs.
Write the rule now.
This is the default rule, and you can tighten it, but do not loosen it after you see your numbers.

| The result | I will say |
|---|---|
| the two configs' changes differ by Δ or more in the direction I predicted, and the two runs' ranges at 60 minutes do not overlap | supported |
| they differ by Δ or more in the other direction, and the ranges at 60 minutes do not overlap | contradicted: the opposite holds on these runs |
| they differ by less than Δ | no difference as large as Δ on these runs, with the ranges reported |
| anything else | inconclusive with two runs per cell, and I say so |

Then name the threats to validity you will report (lecture 22): blinding failures (your could-tell share at each length), judge bias toward longer outputs (lecture 24), the rough length estimate, and two runs per cell.
Say which one worries you most for your hypothesis.

I keep the default rule in the table above as written, comparing each config's change in `level_fit` from 10 to 60 minutes against delta = 1.0 and checking whether the 60-minute ranges overlap.

Threats to validity I will report:
- Blinding failures: the could-tell share at 10 and 60 minutes.
- Judge bias toward longer outputs: never comparing 10 against 60 minutes blind, while noting any length bias in automated judge scores.
- Rough length estimate: 150 words per minute misses time spent on diagrams and exercises.
- Two runs per cell: noisy mean and range estimates and only two blind pairs per length.

Two runs per cell worries me most, because with only two runs any single outlier creates overlapping ranges and pushes the outcome to inconclusive.

---

## 5. Outcome (write this after the fact)

What did each measure show, cell by cell?
Which row of the table in section 4 is it?
Did the lessons meet their lengths, and what did the cost per minute of lesson do?
What would you do next, and what would you want a reader to take from this?

Measures by cell:
- Primary measure (`jobs.teach.judge.level_fit`): `c1-skills` scored mean 4.00 (range 4 to 4) at 10 minutes and 5.00 (range 5 to 5) at 60 minutes (change +1.00); `final` scored mean 4.00 (range 4 to 4) at 10 minutes and 4.00 (range 4 to 4) at 60 minutes (change 0.00).
- Blind comparisons: `final` won 1 of 2 (50%, p = 1.00) at 10 minutes (`20261210-042712-teach`) and 2 of 2 (100%, p = 0.50) at 60 minutes (`20261210-042910-teach`).
- Length accuracy (`teach_length_ratio`): `c1-skills` hit 0.91 (0.82 to 1.00) at 10 minutes and missed length at 0.52 (0.50 to 0.53) at 60 minutes; `final` met length in both cells at 1.12 (1.10 to 1.14) and 0.84 (0.84 to 0.84).
- Cost against length (tokens per requested minute): `c1-skills` went from 45.5k tokens per minute at 10 minutes (454.5k total) to 12.8k at 60 minutes (765.0k total); `final` went from 186.8k per minute at 10 minutes (1.87M total) to 55.4k at 60 minutes (3.32M total). `final`'s overhead (`final` minus `c1-skills`) grew from 1.41M tokens at 10 minutes to 2.56M at 60 minutes (1.81x, well below 6x), so overhead grew slower than lesson length.

Decision rule outcome: this lands in row 2 of section 4, **contradicted: the opposite holds on these runs**, because the configs' `level_fit` changes differed by 1.00 point (equal to delta) in the opposite direction and the 60 minute ranges (5 to 5 versus 4 to 4) did not overlap. Per section 3, I flag the `c1-skills` 60 minute cell as confounded by length: it wrote roughly 31 estimated minutes instead of 60, which likely kept it simpler for the judge while `final` actually wrote a 50 minute lesson.

Threats to validity: blinding failed completely (could tell 2 of 2, 100%, at both 10 and 60 minutes), the `c1-skills` 60 minute length miss confounded automated `level_fit`, and the 150 words per minute estimate is rough though 0.52 versus 0.84 reflects a clear word count difference. Surprisingly, two runs per cell did not force an inconclusive overlap here because every cell had zero spread on `level_fit`.

Next, I would drop `source-researcher` from `final` so 60 minute lessons keep their 0.84 length accuracy without dense jargon holding `level_fit` at 4. The main takeaway is that splitting the pipeline paid off most on hitting the 60 minute length target and spreading fixed subagent overhead across more minutes, while a single agent silently fell short on length.

---

## 6. Amendments

Dated entries only, one per change, each saying what changed and why.
Leave this section as it is if nothing changed.
