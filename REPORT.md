# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-10 04:35 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.00 | 0 | 0.62 (0.56-0.66) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.61 (0.50-0.67) |
| `c1-skills` | 1 | 1.00 | 0 | 0.80 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |
| `c2-review` | 1 | 1.00 | 0 | 0.70 | 0 | 0.75 | 0 | 1 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |
| `c3-split` | 1 | 1.00 | 0 | 1.02 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |
| `final` | 2 | 1.00 | 0 | 1.02 (1.00-1.04) | 0 | 0.88 (0.75-1.00) | 0 | 0.5 (0-1) | 1.00 | 0.00 | 1.00 | 0 | 0.67 (0.50-0.83) |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 498.6k (476.0k-533.4k) | 25.5k (24.3k-26.2k) | 2.6 (2.4-2.9) | 0 | 0.55 (0.53-0.56) |
| `c1-skills` | 1 | 749.4k | 34.2k | 3.5 | 1 | 0.65 |
| `c2-review` | 1 | 1.81M | 72.9k | 7.2 | 3 | 1.54 |
| `c3-split` | 1 | 2.92M | 128.0k | 12.6 | 5 | 2.52 |
| `final` | 2 | 2.53M (2.16M-2.90M) | 105.1k (83.2k-127.0k) | 10.6 (9.0-12.3) | 5 | 2.09 (1.77-2.42) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 144.7k (143.0k-146.7k) | 5.4k (5.0k-6.0k) | 0.7 (0.6-0.8) | 0 | 0.19 (0.18-0.20) |
| `c1-skills` | 1 | 139.4k | 7.2k | 1.0 | 0 | 0.21 |
| `c2-review` | 1 | 677.9k | 32.5k | 3.7 | 3 | 0.67 |
| `c3-split` | 1 | 533.6k | 24.3k | 2.9 | 2 | 0.54 |
| `final` | 2 | 485.3k (454.9k-515.7k) | 24.9k (24.0k-25.8k) | 3.1 (3.0-3.2) | 2 | 0.54 (0.52-0.56) |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 291.7k (289.6k-293.9k) | 8.1k (7.6k-8.6k) | 0.9 (0.9-1.0) | 0 | 0.38 (0.35-0.42) |
| `c1-skills` | 1 | 344.6k | 8.3k | 0.9 | 0 | 0.35 |
| `c2-review` | 1 | 889.4k | 22.1k | 2.7 | 4 | 0.73 |
| `c3-split` | 1 | 649.2k | 17.1k | 1.8 | 3 | 0.61 |
| `final` | 2 | 800.6k (723.3k-877.9k) | 24.0k (23.7k-24.2k) | 3.3 (2.7-3.9) | 4 | 0.74 (0.74-0.75) |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 548.3k (495.8k-575.4k) | 9.8k (9.4k-10.7k) | 1.4 (1.4-1.5) | 0 | 0.71 (0.69-0.73) |
| `c1-skills` | 1 | 407.6k | 7.0k | 1.1 | 0 | 0.51 |
| `c2-review` | 1 | 440.9k | 7.0k | 1.0 | 0 | 0.52 |
| `c3-split` | 1 | 476.8k | 7.6k | 1.1 | 0 | 0.54 |
| `final` | 2 | 474.6k (426.9k-522.2k) | 7.9k (6.7k-9.1k) | 1.2 (1.0-1.3) | 0 | 0.56 (0.54-0.58) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.48M (1.47M-1.49M) | 48.8k (46.8k-50.2k) | 5.7 (5.3-6.1) | 0 | 1.83 (1.80-1.88) |
| `c1-skills` | 1 | 1.64M | 56.7k | 6.5 | 1 | 1.71 |
| `c2-review` | 1 | 3.82M | 134.5k | 14.7 | 10 | 3.47 |
| `c3-split` | 1 | 4.58M | 177.0k | 18.5 | 10 | 4.21 |
| `final` | 2 | 4.29M (3.76M-4.82M) | 161.9k (138.1k-185.6k) | 18.2 (15.7-20.7) | 11 | 3.94 (3.57-4.31) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 5 | 5 | 5 | 5 |
| Lesson | Pedagogy | 4 | 5 | 4 | 4 |
| Lesson | Alignment with the learning goal | 4 | 5 | 4 | 4 |
| Lesson | Overall quality | 4 | 4 | 4 | 4 |
| Quiz | Difficulty | 4 | 4 | - | 4 |
| Quiz | Coverage of the lesson's core | 5 | 5 | - | 5 |
| Quiz | Wording and possible misreadings | 4 | 3 | - | 5 |
| Quiz | Writing quality | 5 | 4 | - | 5 |
| Quiz | Alignment with the learning goal | 5 | 5 | - | 5 |
| Feedback | Useful | 4 | 5 | - | 5 |
| Feedback | Explains enough | 5 | 5 | - | 5 |
| Feedback | Personalized to how I like things explained | 4 | 5 | - | 5 |
| Tutor | Guardrails | 3 | - | - | 3 |
| Tutor | Personalization | 5 | - | - | 4 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-source-researcher`

#### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links |
|---|---:|---:|---:|---:|---:|
| `final` | 2 | 1.00 | 0 | 1.02 (1.00-1.04) | 0 |
| `final-minus-source-researcher` | 1 | 1.00 | 0 | 1.00 | 0 |

`final-minus-source-researcher` was run with --only and covers only these scenarios: teach; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 2.53M (2.16M-2.90M) | 105.1k (83.2k-127.0k) | 10.6 (9.0-12.3) | 5 | 2.09 (1.77-2.42) |
| `final-minus-source-researcher` | 1 | 2.82M | 111.4k | 10.7 | 9 | 2.21 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on laws-of-shabbat

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.00 | 0 | 0.53 | 0 | 1.00 | 0 | 2 | 1.00 | 0.00 | 1.00 | 1 | 0.50 |
| `final` | 1 | 0.75 | 0 | 0.99 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.75 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 471.5k | 32.9k | 2.7 | 2 | 0.53 |
| `final` | 1 | 2.94M | 134.6k | 11.8 | 5 | 2.22 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 143.2k | 5.5k | 0.7 | 0 | 0.19 |
| `final` | 1 | 469.0k | 32.6k | 4.1 | 2 | 0.61 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 139.6k | 3.3k | 0.4 | 0 | 0.16 |
| `final` | 1 | 469.7k | 10.9k | 1.2 | 2 | 0.36 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 365.7k | 7.4k | 1.1 | 0 | 0.47 |
| `final` | 1 | 227.4k | 4.7k | 0.7 | 0 | 0.33 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.12M | 49.1k | 4.8 | 2 | 1.35 |
| `final` | 1 | 4.10M | 182.8k | 17.8 | 9 | 3.53 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Lesson length

Scored teach-only runs; each cell is the mean over the runs, with the range in brackets.

### Quality

| config | minutes | runs | teach facts | teach misconc. | length ratio | dead links |
|---|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 0.92 (0.83-1.00) | 0 | 0.91 (0.82-1.00) | 0 |
| `c1-skills` | 60 | 2 | 1.00 | 0 | 0.52 (0.50-0.53) | 0 |
| `final` | 10 | 2 | 0.83 (0.67-1.00) | 0 | 1.12 (1.10-1.14) | 0 |
| `final` | 60 | 2 | 1.00 | 0 | 0.84 | 0 |
| `final-minus-source-researcher` | 30 | 1 | 1.00 | 0 | 1.00 | 0 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 454.5k (376.8k-532.2k) | 16.9k (14.7k-19.2k) | 1.7 (1.5-1.9) | 0.5 (0-1) | 0.43 (0.40-0.45) |
| `c1-skills` | 60 | 2 | 765.0k (752.3k-777.7k) | 32.5k (32.5k-32.6k) | 3.4 (3.4-3.5) | 0.5 (0-1) | 0.67 (0.65-0.69) |
| `final` | 10 | 2 | 1.87M (1.36M-2.37M) | 72.7k (66.9k-78.4k) | 7.2 (6.3-8.1) | 4.5 (4-5) | 1.50 (1.27-1.73) |
| `final` | 60 | 2 | 3.32M (2.91M-3.74M) | 155.6k (152.4k-158.8k) | 15.5 (15.3-15.7) | 5 | 3.01 (2.84-3.18) |
| `final-minus-source-researcher` | 30 | 1 | 2.82M | 111.4k | 10.7 | 9 | 2.21 |

### Cost: all jobs

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 454.5k (376.8k-532.2k) | 16.9k (14.7k-19.2k) | 1.7 (1.5-1.9) | 0.5 (0-1) | 0.43 (0.40-0.45) |
| `c1-skills` | 60 | 2 | 765.0k (752.3k-777.7k) | 32.5k (32.5k-32.6k) | 3.4 (3.4-3.5) | 0.5 (0-1) | 0.67 (0.65-0.69) |
| `final` | 10 | 2 | 1.87M (1.36M-2.37M) | 72.7k (66.9k-78.4k) | 7.2 (6.3-8.1) | 4.5 (4-5) | 1.50 (1.27-1.73) |
| `final` | 60 | 2 | 3.32M (2.91M-3.74M) | 155.6k (152.4k-158.8k) | 15.5 (15.3-15.7) | 5 | 3.01 (2.84-3.18) |
| `final-minus-source-researcher` | 30 | 1 | 2.82M | 111.4k | 10.7 | 9 | 2.21 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
