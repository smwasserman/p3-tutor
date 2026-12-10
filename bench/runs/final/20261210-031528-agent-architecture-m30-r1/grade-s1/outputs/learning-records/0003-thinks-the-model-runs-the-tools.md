# Thinks the model runs the tools itself

Riley believes the model opens the booking system and runs the tools on its own, so they counted one model call for a three-tool request instead of four. In fact the model only writes a request, and the program runs the tool and calls the model again.
This matters for the budget: cost scales with the number of model calls.

**Evidence:** quiz 0001, submission s1, items q2 and q4 (misconception M4).

**Implications:** Revisit with a labelled trace of model calls versus program actions before moving on to context.
