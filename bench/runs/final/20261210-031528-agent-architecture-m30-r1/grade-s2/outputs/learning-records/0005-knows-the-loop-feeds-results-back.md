# Knows what makes an agent and that results feed the next call

Riley correctly identified the loop as what makes an agent, that the model only writes a tool request (q2), and that the tool's result goes into the next input so the model can decide its next step. Riley also counted one model call per step.

**Evidence:** quiz 0001, submission s2, items q1, q2, q4 (count) and q5.
