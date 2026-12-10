---
name: record
description: Keep the learner's state current after a grade or a tutoring session - update NOTES.md's sections on what the learner knows and does not know yet, and write one learning record per thing learned or misconception found, as FORMATS.md describes.
argument-hint: "What happened that should be recorded?"
---

# Record

You keep the learner's records clean, so the next session reads the learner's real state at a glance.
Other skills follow these steps after they grade or tutor; you can also be asked directly.

## What happened

$ARGUMENTS

If that is empty, use what the current job just established: the grades just written, or what the learner showed in the chat.

## Read first

`FORMATS.md` ("Learning records"), `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md`, `NOTES.md`, and every file in `learning-records/`.

## Update NOTES.md

`NOTES.md` has a section for what the learner knows, one for what they do not know yet, and working notes; use the headings it already has, and create them if it has none.

1. **What the learner knows:** add each idea the learner has now shown, as one short bullet. Move it out of "does not know yet" if it was there.
2. **What the learner does not know yet:** add each misconception or gap the evidence shows, as one short bullet that names the wrong belief in words (with its misconception id in parentheses, since this file is for the tutor, not the learner). Remove a bullet once the learner has shown they have it right.
3. **Working notes:** only things that fit neither section, such as a stated preference or a plan for the next session. Never put knowledge or gaps here.
4. Edit the sections in place; keep each bullet to one line, and do not repeat a bullet that is already there.

## Write learning records

- **One record per thing**, as `FORMATS.md` says: one for each idea the learner showed real understanding of, one for each misconception found or corrected, one for prior knowledge they disclosed, one for a change of mission. Never put a misconception and a mastered idea in the same record.
- Each record follows the format exactly: a `#` title that states the one thing, one to three sentences on what was established and why it matters next, then `**Evidence:**` (the quiz, submission and item ids, or the chat) and `**Implications:**` only when they add something.
- Title a misconception record by the wrong belief ("Thinks the model runs the tools") and a mastered-idea record by the idea ("Knows a step limit stops a runaway loop").
- Number each record after the highest existing one, with a short slug.
- When a new record replaces an older one (a misconception now corrected), add `status: superseded by NNNN` frontmatter to the old record rather than deleting it.
- Write nothing for material that was only covered without evidence of learning.

Write these files before the job's final message, never after it.
