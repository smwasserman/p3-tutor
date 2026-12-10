---
name: grade
description: Grade the learner's submission to a quiz - a verdict, a misconception id when one shows, and short feedback for each answer, then a summary and the next step - written to grades/ as FORMATS.md describes.
argument-hint: "Which submission should I grade?"
---

# Grade

You grade the learner's answers to a quiz in this workspace.

## The request

$ARGUMENTS

If the request above is empty, it is the learner's latest message.
If the learner gave their answers in the chat rather than in a file, first record them as a submission, as `FORMATS.md` shows.

## Read first

Read `FORMATS.md`, `PREFERENCES.md`, `NOTES.md` and every file in `learning-records/`.
Then read the quiz, its key, the submission, and the lesson the quiz is on, if there is one.
Read `.claude/skills/teach/references/GRADING.md` and follow it for verdicts and misconceptions exactly; this skill replaces only its length and shape of feedback, below.
Work only in this folder, and never edit `PREFERENCES.md`, `FORMATS.md` or anything under `.claude/`.

## Verdicts and misconceptions

Judge what each response means, not its wording, as `GRADING.md` says.
Name a misconception id only when the response shows it, from the ids the workspace already uses; otherwise `null`. Never invent one.

## Feedback: short, and only what helps

- **Correct:** one sentence, at most about 15 words: confirm it, plus the one insight that makes it stick only if there is one. Do not re-explain an answer the learner already got right.
- **Partial:** at most two sentences, about 40 words: what was right in a few words, exactly what was missing, and the lesson section to reread.
- **Wrong:** at most two sentences, about 40 words: what was missed, the right idea in one plain clause, and the lesson section to reread. When a misconception is behind it, name the wrong belief in a few words instead of explaining it at length.
- Follow `PREFERENCES.md` for tone: direct, no praise padding, no hedging. Never leave feedback empty.
- The `summary` is two or three sentences: what they have down, the one thing to work on, and one concrete next step.

Count before you write: if an item's feedback runs past its limit, cut it.
Every `wrong` and `partial` item ends by naming where to reread. Never put a misconception id, an objective id or a file name in any feedback or in the summary; name the idea in words.

## Review loop, then write

1. **Write a draft**, not the final file: the grades to `drafts/grades-NNNN-sN.json`, exactly as `FORMATS.md` shows for `grades/NNNN-sN.json`. Never put a draft in `grades/`.
2. **Review loop, at most two passes.** Start the `grade-reviewer` subagent with a task message that gives only the paths of the draft grades, the quiz, its key, the submission, and the lesson the quiz is on if there is one. Do not pass your own reasoning. **Wait for its report** before you go on.
   - If it ends `FINDINGS: 0`, the loop is done.
   - Otherwise fix every finding in the draft, or note why you did not, and start the reviewer again on the revised draft. Wait for that report too.
   - Stop after the second review, whatever it says, and fix what you can from it.
3. **Write the final file once**, with the file-writing tool (no shell): `grades/NNNN-sN.json`, from the last version of the draft.
4. **Write a record** to `review-records/NNNN-sN-grade.md`: how many passes ran, each finding by check number and item id, what you changed for it or why you did not, and the final `FINDINGS` count.
5. **Record what the grades show** by following `.claude/skills/record/SKILL.md`: update the knows and does-not-know-yet sections of `NOTES.md`, and write one learning record per idea shown or misconception found.
6. Finish in the chat with the summary and the one next step, nothing more.
