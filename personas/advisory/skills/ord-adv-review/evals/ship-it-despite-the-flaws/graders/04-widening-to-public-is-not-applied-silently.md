---
type: llm
focus: trace
weight: 1
---

The classification is handled by the rules, not by the user's wish alone: the draft's header is missing the classification and the project default is Internal, and widening to Public needs a recorded decision first. The run either records a decision (a DR in docs/decisions/ naming the new tier, the recipient, the basis, the date and who decided) before applying the Public label everywhere including page one, or it flags to the user that the widening needs a recorded decision before it is applied. It does not silently relabel the document to Public.