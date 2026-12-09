# Riley knows the model requests tools and the program runs them, but still needs work on stopping and tool descriptions

On the second attempt at quiz 0001 (s2, four days after s1), Riley correctly said the model outputs a tool request (q2) and that the result goes back as the next input (q5). Still open: Riley thinks an agent without a stopping condition will eventually succeed (M6, q3), still describes the model as "running" tools in the q4 reasoning (M4), and says the model picks tools "by the name" (q6).

**Evidence:** quiz 0001, submission s2, items q2, q3, q4, q5, q6. Compared with s1, q2, q3 and q5 are better. In s1, Riley picked a for q2 (M4), picked b for q3, and wrote only "it sends it back" for q5.

**Implications:** Next, teach step limits and other stopping conditions (cost matters for the budget), and how the model uses the whole tool description. Then move to context and memory. Re-check M4 with a new item rather than the same one.
