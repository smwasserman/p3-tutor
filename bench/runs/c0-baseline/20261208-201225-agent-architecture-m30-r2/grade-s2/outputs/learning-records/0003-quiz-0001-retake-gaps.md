# Loop and tool-result flow are solid; M4, M6 and tool descriptions still need work

On the spaced retake of quiz 0001 (s2), Riley correctly identified the loop as what makes an agent, said the model outputs a tool request rather than running anything, and explained that the result goes back as the model's next input so it can decide what to do.
Still open: Riley reasoned that the model "runs" each tool itself (M4), expected an agent to "eventually fix" a stuck bug with no stopping condition (M6), and said the model picks tools "by the name" rather than from full descriptions.

**Evidence:** quiz 0001, submission s2, items q1, q2, q5 (correct), q3 (wrong, M6), q4 (right count, M4 in the reasoning), q6 (partial).

**Implications:** Before building on this, revisit who runs the tools and add stopping conditions (step limit, cost cap) to the loop sketch. Tool descriptions are the natural bridge to the mission goal of writing one for a makerspace tool.
