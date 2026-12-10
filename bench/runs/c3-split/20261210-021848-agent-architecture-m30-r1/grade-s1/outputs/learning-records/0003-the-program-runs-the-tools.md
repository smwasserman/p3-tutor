# The model requests tools; the program runs them (not yet understood)

On quiz 0001 (s1), Riley got the agent loop and the need for a stopping condition right, and knows the model picks tools from their names and descriptions. Riley still believes the model runs the tools itself (q2, q4), so every step is not yet seen as a separate model call, and also believes the assistant remembers earlier sessions automatically (q6).

**Evidence:** quiz 0001, submission s1, items q2, q4 and q6; correct on q1 and q3.

**Implications:** Before building on context and memory, correct who does what: the model outputs a request, the program runs it and calls the model again. Memory is not automatic; it is something the program must supply, which leads into the context and memory lesson.
