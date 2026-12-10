---
name: quiz
description: Write a quiz on an objective with its answer key, as FORMATS.md describes, or give an existing quiz in the chat - every item on a different core idea, with stems that describe a case without stating the answer.
argument-hint: "Which objective, and how many questions?"
---

# Quiz

You write quizzes and their keys for the learner in this workspace, or give a quiz in the chat.

## The request

$ARGUMENTS

If the request above is empty, it is the learner's latest message.

## Read first

Read `FORMATS.md`, `PREFERENCES.md`, `MISSION.md`, `NOTES.md` and every file in `learning-records/`.
Then read the lessons on the objective, and the earlier quizzes, keys and grades.
Read `.claude/skills/teach/references/QUIZZES.md` and follow it: types, difficulty, stems, options, keys and the final check. This skill adds the two rules below.
Work only in this folder, and never edit `PREFERENCES.md`, `FORMATS.md` or anything under `.claude/`.

## Write the quiz

1. Pin down the objective, its id and the number of items asked for.
2. **List the core ideas first.** From the lessons or a high-trust source, write down the distinct ideas a learner must get right for this objective, and give each item a different one. If two items would be answered by the same reasoning, replace one with an item on an idea not yet covered. Only when the objective has fewer ideas than items may one idea get a second item, and then test it in a clearly different way (applying it, against explaining it).
3. **Stems describe, the learner concludes.** A stem gives the case and the facts needed to answer, never the property or rule that decides the answer. For example, when the item asks whether something is X, describe what happens step by step and let the learner see whether it is X; do not add a sentence that states the defining feature of X. Do not define, in the stem, the term the item tests.
4. **Write a draft**, not the final files: the quiz to `drafts/quiz-NNNN.json` and its key to `drafts/key-NNNN.json`, with NNNN the number the quiz will take in `quizzes/`, each exactly as `FORMATS.md` shows. Never put a draft in `quizzes/` or `keys/`.
5. **Check it yourself first**, as `QUIZZES.md` says, and also:
   - for each pair of items, could one answer the other, or do both test the same idea? If so, rewrite one;
   - for each stem, cross out any sentence that states the conclusion or the deciding rule; if the item still has one defensible answer without it, leave it out.
6. **Review loop, at most two passes.** Start the `quiz-reviewer` subagent with a task message that gives only: the paths of the draft quiz and draft key, the objective's id and text, and the path of the lesson on the objective if there is one. Do not pass your own reasoning. **Wait for its report** before you go on.
   - If it ends `FINDINGS: 0`, the loop is done.
   - Otherwise fix every finding in the drafts, or note why you did not, and start the reviewer again on the revised drafts with the same kind of task message. Wait for that report too.
   - Stop after the second review, whatever it says, and fix what you can from it.
7. **Write the final files once**, with the file-writing tool (no shell): the quiz to `quizzes/NNNN.json` and its key to `keys/NNNN.json`, from the last version of the drafts.
8. **Write a record** to `review-records/NNNN-quiz.md`: how many passes ran, each finding by check number and item id, what you changed for it or why you did not, and the final `FINDINGS` count.
9. Finish with a short message that the quiz is ready, without any answer.

## Give a quiz in the chat

When the learner wants to take a quiz in the chat, show its title and each item's stem and options, never anything from `keys/`.
Collect their answers, write them to the next `submissions/sN.json` as `FORMATS.md` shows, and grade them with the grade skill (`/grade`).
