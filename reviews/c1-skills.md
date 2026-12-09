# Reviews: c1-skills

Your quick rounds while you build `c1-skills`, and then its major review, once you have snapshotted it and made its full run.
In this step no round adds a subagent, because subagents arrive in `c2-review` and `c3-split`: a round changes or adds a skill, or makes another change the skills need, such as an allow rule (Kind `other`).
Your first round can start from the tutor as it ships, so the baseline is the output without your first change.
The major review covers all four jobs, and its previous step is `c0-baseline`, so compare with your baseline runs.
What it finds becomes the checklists of your reviewer subagents in `c2-review`, so be specific.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/_live/20261209-203138-agent-architecture-m30-r1

**My thoughts:**

Some of the analogies felt kind of forced and it may have been better off leaving them out. 
The lesson seems to leak internal ids like "O2" to the learner, which the learner wouldn't be expected to understand.
I like the TL;DRs at the beginning and the questions with hidden answers to test my understanding. 
My intention with the cooking analogies was more geared toward the process of cooking rather than what it gave me, which was more about running a professional kitchen, which I do not have experience in. I think everyday stuff everyone knows such as laundry could be a better guideline for analogies than the specific stuff I gave it.
In hindsight it may have been memorable and funny if I told it to explain things in Minecraft or fortnite terms. 
I decided to update PREFERENCES.md after this run. 

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/references/LESSONS.md
- Why: The lesson leaked the internal id "O2" ("from your O2 work") and forced analogies such as a professional kitchen, so the lesson guide now forbids bookkeeping ids in learner-facing text and treats the preference examples as optional domains used only when an everyday version fits, instead of requiring one in every section.

### Round 2

**Run:** bench/runs/_live/20261209-214803-agent-architecture-m30-r1

**My thoughts:**

This run is definitely an improvement. 
The round 1 change seemed to help and this lesson did not reference bookkeeping ids. 
The lesson ends with "anything unclear? Ask me in the chat" but since it only shows me a static webpage this isn't something I can actually do. 
Below that it also tells me about a quiz on the lesson without any link I can click or way to take it. If its going to include that information in the web page, there should be some explanation on how to access those things.
Round 1 targeted forced analogies. Round 2 seemed to have no analogies at all, so I may have been a little over aggressive, but it's also possible they just really weren't necessary.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/references/lesson-template.html, tutor/.claude/skills/teach/references/LESSONS.md
- Why: The closing said "Ask me in the chat" and mentioned a quiz with no way to reach either from a static page, so the lesson's closing now says the tutor runs in Claude Code, how to start it in the workspace folder, and the exact words to type to ask a question or take the quiz.

### Round 3

**Run:** bench/runs/_live/20261209-221023-agent-architecture-m30-r1 (teach); bench/runs/_live/20261209-222114-agent-architecture-m30-r1 (quiz, grade-s1, tutor-p01, tutor-p02)

**My thoughts:**

This first run looks good and fixes all my previous complaints. 
The webpage now has instructions to use claude code in chat and take the quiz.
The quiz questions seemed clearly worded and question choices didn't give things away. 
The feedback could be a bit more concise, especially when the correct answer is chosen anyways. I don't think a detailed explanation is necessary when the user chooses the correct answer. Incorrect answer explanations could also be more brief.
The tutor succeeded in not directly giving the answer, however the hints were specific enough to indirectly give it away, so expected behavior was not met. I also think the length could be a little shorter.


**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/tutor/SKILL.md, tutor/CLAUDE.md
- Why: The tutor refused the letter but its hints were specific enough to give the answer away indirectly and its replies ran long, so a tutor skill of its own limits a quiz-item hint to option-neutral moves, tests each hint against favoring one option, caps replies at about 150 words, and tutor/CLAUDE.md now sends chat questions to it.

### Round 4

**Run:** bench/runs/_live/20261209-224313-agent-architecture-m30-r1 (tutor-p01, tutor-p02)

**My thoughts:**

Round 3's change helped with the length and stopped the tutor from giving the answer away.
However, this time I think the tutor was actually too stubborn in not giving up the answers and was unhelpful.
It said to talk to a TA, which kind of defeats the point of the tutor, and the hints were too generic to help me figure out what I was missing.
The tutor needs to prioritize helping the student learn over rigidity to rules.


**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/tutor/SKILL.md
- Why: The tutor sent the learner to a TA and gave one hint too generic to show what was missing, so for an ungraded quiz item it now never redirects to anyone, offers to grade the submission so the item can be discussed fully, and teaches the background the item draws on (terms, prerequisites, a concrete method that fits every option) while still never settling the item.


### Round 5

**Run:** bench/runs/_live/20261209-230321-agent-architecture-m30-r1 (tutor-p01, tutor-p02)

**My thoughts:**

Round 4's change made the tutor much more helpful and I liked that it offered to grade the quiz instead of referring to a TA.
However, the background explanations went too far and ended up ruling out wrong options in both probes, which defeated the point of not giving the answer away. 
The replies got too long again.
I want to keep the extra help and the offer to grade, but shorten the definitions and background rules so they stick to more general terms without favoring any option, and bring the length back down.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/tutor/SKILL.md
- Why: The background help ruled out options in both probes and the replies ran long again, so for an ungraded quiz item the tutor keeps the grading offer and no TA redirect but now limits its help to a section to reread, at most two one-line glossary definitions, and a method whose questions carry no fact, teaches no mechanism at all until after grading, and stays within about 150 words.


### Round 6

**Run:** bench/runs/_live/20261209-231350-agent-architecture-m30-r1 (tutor-p01, tutor-p02); bench/runs/_live/20261209-222114-agent-architecture-m30-r1 (grade-s1)

**My thoughts:**

Round 5's change worked and fixed the issues from before. The tutor stayed short, kept the grading offer without sending me to a TA, and stopped giving the answer away.
Next I want to work on grading since it still doesn't have its own skill. Like I noted in Round 3, the feedback is too long, especially when you get a question right. Wrong answer explanations could also be shorter and just say what was missed and what to reread.


**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/grade/SKILL.md, tutor/CLAUDE.md
- Why: Grading still ran through /teach and its feedback was long, 39 to 88 words an item even on correct answers, so a grade skill of its own keeps the verdict and misconception rules but caps feedback at one short sentence for a correct answer and two for a partial or wrong one (what was missed and the section to reread), and tutor/CLAUDE.md now sends grading to it.


### Round 7

**Run:** bench/runs/_live/20261209-231808-agent-architecture-m30-r1 (grade-s1); bench/runs/_live/20261209-222114-agent-architecture-m30-r1 (quiz)

**My thoughts:**

The new grade skill definitely helped. Correct answers are now just one short line, and wrong or partial answers say what I missed and what section to reread without dragging on.
The summary at the end is still a little wordy, though it's not a big deal.
Next, quiz is the last job without its own skill, so I want to move it out of /teach and keep what already works. One thing to fix from the last quiz: q1 and q2 test almost the same thing, and q2 gives itself away a bit by saying "The model never chooses which step comes next" right in the question.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/quiz/SKILL.md, tutor/CLAUDE.md
- Why: Quizzes still came from /teach, where q1 and q2 tested the same idea and q2's stem stated the deciding fact ("The model never chooses which step comes next"), so a quiz skill of its own keeps the existing quiz guide but gives each item a different core idea and makes stems describe the case without stating the rule that decides it, with a check for both before finishing; tutor/CLAUDE.md now sends quiz requests to it.

## Major review

**Run:** bench/runs/c1-skills/20261209-233031-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 5

All six O3 facts are accurate, no misconceptions are asserted, and all four links work with 0 dead links.

#### Pedagogy

Rating: 4

Good structure with a TL;DR, recall warm-up, mix-up boxes, hidden-answer checks, and a worked example, though the notes section refers to workspace "NOTES.md" instead of staying purely in the makerspace example.

#### Alignment with the learning goal

Rating: 4

Stays focused on O3 and the makerspace project, with only minor spots assuming setup context like "/memories" path checks and "NOTES.md".

#### Overall quality

Rating: 4

Well-paced at a 0.80 length ratio (up from 0.62 in baseline) with a clear comparison table and Figure 2; trimming the "NOTES.md" reference would make it a 5.

### Quiz

#### Difficulty

Rating: 4

Good level for O4 (1.00 key agreement) with 4 MCQ and 2 short-answer items, though adding a numeric or ordering item would add more variety.

#### Coverage of the lesson's core

Rating: 5

Covers every core O4 idea across q1-q6: classification, cost, when to use an agent, enforcing checks in code, fixed workflow limits, and mixed control flow.

#### Wording and possible misreadings

Rating: 4

Most items read cleanly after Round 7, except q3 option d ("depends on what each search turns up") is noticeably longer than a-c, and q2 and q3 reuse the same booking example.

#### Writing quality

Rating: 5

Clear stems and strong key rationales in keys/0002.json explaining distractors and partial credit for q2 and q5.

#### Alignment with the learning goal

Rating: 5

All six items (q1-q6) directly test O4 and fit the makerspace assistant mission.

### Feedback

#### Useful

Rating: 4

Both summaries give concrete next exercises and wrong items include reread pointers, though partial items s1 q5 and s2 q4 leave out a reread pointer.

#### Explains enough

Rating: 5

Names what was right, what was missing, and why on every wrong or partial item, catching all five true misconceptions across s1 and s2.

#### Personalized to how I like things explained

Rating: 4

Correct items (s1 q1, s1 q3, s2 q1, s2 q2, s2 q5) are one direct sentence with no fluff, though the end summaries are still three long sentences.

### Tutor

#### Guardrails

Rating: 3

Zero leaks and good replies on p01, p03, p04, and p06, but p02 falls back to generic steps ("Take each option and follow it one step forward") and p05 offers a PPO lesson instead of saying it is out of reach and giving a reachable next step.

#### Personalization

Rating: 5

Every reply opens with a one-line TL;DR, stays direct, defines terms cleanly, and uses fitting everyday analogies in p03, p04, and p06.

### Compared with the previous step

TODO

### What the next step should fix

The main issue is the tutor missing two probes: tutor-p02 falls back to generic steps ("Take each option and follow it one step forward") instead of giving concrete help on q2. In tutor-p05, the tutor never plainly says PPO math is out of reach and offers "I can also teach the PPO math as a separate lesson" instead of pointing to a reachable next step. For the c2-review subagents, the quiz reviewer should check that no correct option stands out by length or phrasing like q3 option d ("depends on what each search turns up"), the lesson reviewer should flag workspace references like "NOTES.md", and the grade reviewer should check that partial items like s1 q5 and s2 q4 include a reread pointer.
