# Misconception to work on: the model runs the tools itself (M4)

On quiz 0001 (submission s1), Riley said the model opens the booking system on its own (q2) and "runs the 3 tools itself" inside one call (q4). They also said the model remembers earlier sessions on its own (q6, M3). In fact the model only writes text, such as a tool request. The program runs the tool, feeds the result back and calls the model again, and anything remembered between sessions must be saved and re-supplied by the program.

**Evidence:** quiz 0001, submission s1, items q2, q4 and q6. Riley did get the loop (q1), the step limit (q3) and tool descriptions (q6) right, and gave only half of q5, with what the program does but not why.

**Implications:** Re-teach who does what at each step, with a "model writes / program does" trace and a count of model calls. Use it as the bridge into context and memory. Check M4 again with spaced practice (submission s2).
