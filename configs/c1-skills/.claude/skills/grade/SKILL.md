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

## After grading

1. Write `grades/NNNN-sN.json` exactly as `FORMATS.md` shows.
2. Write a learning record for what the grades show, in the format in `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md`, and update `NOTES.md`.
3. Finish in the chat with the summary and the one next step, nothing more.
