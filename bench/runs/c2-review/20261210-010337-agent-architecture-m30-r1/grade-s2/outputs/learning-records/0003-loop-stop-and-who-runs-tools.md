# Riley knows the loop's shape but still holds two misconceptions about it

On the second attempt at quiz 0001 (s2), Riley correctly identified what makes an agent, what the model outputs when it picks a tool, and that a tool's result goes back in as the next input. Still open: Riley expected a stuck agent to fix the bug eventually (no stopping condition needed), and reasoned that the model runs the tools itself, even though the call count was right. Riley also picks a tool by its name alone.

**Evidence:** quiz 0001, submission s2, items q3, q4 and q6 (q1, q2 and q5 correct).

**Implications:** Before context and memory, revisit stopping conditions and that the program runs the tools, ideally on the makerspace assistant's own loop, and the role of a full tool description.
