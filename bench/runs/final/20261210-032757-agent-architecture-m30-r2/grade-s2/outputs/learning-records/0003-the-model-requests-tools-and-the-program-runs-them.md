# Knows what the model outputs for a tool request, and how results flow back

Riley correctly said the model outputs a request naming the tool with arguments, that each step is a separate model call, and that the tool's result is fed back as the model's next input.
This is the base for context and memory, which builds on what the model sees at each call.

**Evidence:** quiz 0001, submission s2, items q1, q2, q4 (the count) and q5.
