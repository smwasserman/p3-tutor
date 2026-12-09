# Loop and tool-call output understood; tool execution and stopping still shaky

On quiz 0001 (submission s2, from memory) Riley correctly identified the loop as what makes an agent, that the model outputs a tool request rather than running anything (q2), and that a tool result goes back as the next input (q5).
Two gaps remain: Riley's q4 reasoning says the model runs the tools itself (M4) despite the right count of 4, and q3 shows M6 (an agent left to run longer will eventually succeed, so no stopping condition is needed).
Tool selection was only partly understood: Riley says the model picks a tool by its name, not by its full description.

**Evidence:** quiz 0001, submission s2, items q2, q3, q4, q5, q6.

**Implications:** Before context and memory, revisit who runs tools (the program) and why loops need a step limit. Teach tool descriptions (name, purpose, parameters), which the mission's tool-writing goal needs.
