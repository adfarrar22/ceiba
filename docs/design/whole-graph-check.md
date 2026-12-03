# Design D — Whole-graph check (DRAFT)

Port to `ceiba/docs/design/whole-graph-check.md`. Depends on Design A (file formats).

## What it checks

A graph makes promises: "these two variables should be unrelated once you know these others".
Example from the current graph (`dag_structure.py`): sst → msl, sst → MSLP_tend, msl → u10, MSLP_tend → u10.
The graph promises **sst and u10 are unrelated once msl and MSLP_tend are known** — all of sst's influence passes through them. (Checked with `networkx`: the current graph makes 6 such promises.)
If the data show sst still predicts u10 after that, the graph is missing something.

Each edge test asks "is this one link real?". This check asks "does the whole graph, with this edge added, still keep its promises?".

## How it runs (per regime)

1. Take the accepted graph plus the candidate edge.
2. List the graph's promises: for each pair of nodes with no edge between them, the set of other nodes that should make them unrelated (standard rule; `networkx` computes it).
3. Test each promise on the storm table with the same link test as check 3 (controls = that set, within-storm deviations, shuffle significance).
4. Compare with the graph **without** the candidate edge.

## Output on the card

| Field | Example |
|---|---|
| Promises tested | 6 |
| Broken with edge | 1 (sst ⟂ u10 given msl, MSLP_tend) |
| Broken without edge | 3 |
| Verdict | pass — edge fixes 2 promises, breaks none new |
