# Thinks the model runs the tools itself

On quiz 0001 Riley said the model opens the booking system and runs all three tools itself, answering after a single call. In fact the model only writes a request as text; the program runs the tool and calls the model again, so each tool request and the final answer are separate model calls.

**Evidence:** quiz 0001, submission s1, items q2 and q4.

**Implications:** Teach the split of work between model and program before context and memory, since both build on what the model is given at each call.
