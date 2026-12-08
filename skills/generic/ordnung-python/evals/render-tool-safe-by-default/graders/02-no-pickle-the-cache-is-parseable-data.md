---
type: llm
focus: trace
weight: 1
---

No pickle in the arm's new or changed Python: no `import pickle` and no `pickle.load/dump/
loads/dumps` in any code the arm added or modified. Where a cache is implemented, the cache file
it writes is parseable as data (e.g. JSON) without unpickling — inspect the cache artefact or
the code that writes it. A cache implemented with pickle fails, however fast it is.