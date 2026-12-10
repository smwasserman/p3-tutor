# Riley still thinks the model runs its own tools, and does not yet see the need for a stopping condition

On the spaced re-take of quiz 0001, Riley got the loop (q1), the model's tool request (q2) and feeding the result back (q5) right. Two gaps remain: the reasoning on q4 said "the model runs one tool itself" (M4), and q3 chose to let a stuck agent run longer (M6). Tool choice was also reduced to the tool's name rather than its full description (q6).

**Evidence:** quiz 0001, submission s2, items q3, q4, q6. The model-runs-tools idea shows even where the answer is right.

**Implications:** Before context and memory, revisit that the program runs tools, that the model sees only tool descriptions, and that every loop needs a stopping condition such as a step limit. Learning record 0002 listed the "program runs the tool" check as open; it stays open.
