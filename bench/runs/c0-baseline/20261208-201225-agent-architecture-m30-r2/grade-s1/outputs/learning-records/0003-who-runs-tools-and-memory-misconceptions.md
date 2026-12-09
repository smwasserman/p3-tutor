# Open misconceptions: the model runs tools itself (M4) and remembers on its own (M3)

On quiz 0001 (first attempt, s1) Riley said the model opens the booking system itself and "runs the 3 tools itself" in one call, and that the model remembers earlier sessions on its own. Riley does understand the loop shape, the need for a stopping condition, and that tools are chosen from their descriptions.

**Evidence:** quiz 0001, submission s1, items q2, q4 (M4) and q6 (M3); q1, q3 correct.

**Implications:** Before building on the loop, make the split explicit: the model writes text, including tool requests; the program runs tools and calls the model again, one call per input. Context and memory lessons should start by showing that each call sees only what the program sends. Check whether s2 (taken later) shows these corrected.
