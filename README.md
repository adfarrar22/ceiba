# Ceiba: Agentic Literature-to-Graph Experiments for Storm Formation and Intensification

*README — DRAFT*

Draft kept in `adfarrar/write-ups/`. Port to the `ceiba` repo once it exists.

## What it is

A modular system that builds a causal graph from the literature.
It extracts claims from papers, tests each claim against storm data and graph rules, and hands
you a card per edge. You make every decision. The output, `graph.yaml`, is read by the DAG-GP model (Yagrumo).

The system does **not** learn the graph from data. Data is used only to check claims that papers make.

## Running it end-to-end

### Phase 1 — Initial build (mostly one-time)

1. **Set up (you)**
   - Write `CONTEXT.md`: goal, nodes, regimes, pinned journals.
   - Write `PROTOCOL.md`: agent rules, stop rules, verdict rules, minimum storm counts.
   - Write the storm list: storm names + years, and storm stages of interest.
2. **Prepare storm data (script, once per storm)**
   - Looks up each storm's track in IBTrACS.
   - Downloads ERA5 for a box around the storm (Copernicus API).
   - Looks up ENSO phase from NOAA's ONI table.
   - Raw downloads go to `data/tmp/` (gitignored). Keep them until the initial build is done, then delete.
   - The small prepared table is kept in the repo.
3. **Check the tests (script, once)**
   - Each test is run on the known-answer model. Tests that fail are not used.
   - The same runs set the minimum storm count each test needs.
4. **Fill the queue (orchestrator)**
   - **First:** one claim for every edge in the current hard-coded graph, so all existing edges are re-checked before anything new.
   - Then: node pairs from the node list with no edge yet.
5. **Run the loop, ≤ 3 claims at a time**
   1. **Corroboration search** — for each claim, search for papers that agree or disagree, and count the independent ones.
   2. **Extract** — pull claims from those papers. If a corroborating paper raises new claims, they are added to the queue **before** the paper is logged in `TRIED.md`.
   3. **Plan the test** — map the claim to the tests, write the expected result, and count the storms in each regime (too few → "untestable", nothing runs).
   4. **Test bench** — run every check on the prepared storm table.
   5. **Card** — show what passed and what failed, with a one-line recommendation.
   6. **You decide** — accept or reject, with a reason. A script writes `graph.yaml`.

### Phase 2 — Maintenance (occasional)

- The literature agent checks for newly published papers it has not seen (`TRIED.md` prevents repeats).
- Drop your own PDFs in `papers/to-scan/` at any time. They skip the triage card.
- New claims go through the same loop. Your effort is reviewing cards.

### Phase 3 — Adding a basin (e.g. the Pacific)

1. Add the basin to `CONTEXT.md` and its storms to the storm list.
2. Run the data-preparation script for the new storms.
3. Claims already in `claims.yaml` that were out of scope for the Atlantic go back in the queue.
4. New searches only for questions not already covered.
5. Each edge gains verdicts for the new basin. Existing verdicts are untouched.

## Data

| Role | Source | Notes |
|---|---|---|
| Storm data (tests run on it) | ERA5 (atmosphere, hourly) + GLORYS12 (ocean, daily), around each track | starts 120 h before the first tropical-depression record |
| Track + intensity | HURDAT2 / IBTrACS | `intensity` node; formation-hour centres extrapolated and flagged |
| Benchmark (independent check) | IBTrACS intensity · approved published equations | never ERA5 |
| ENSO phase | NOAA ONI | looked up automatically |
| Threshold-setting storms | small separate set (pre-2016 where possible) | never used to test claims |
| Later | buoys · HAFS · wave-relative tracking | added in later builds |

Full reasoning: `docs/test-bench_reasoning.md` §8b–8d.

## Checks run on every claim

Full reasoning and sources: `docs/test-bench_reasoning.md` (§4b quick reference).

| # | Check | Question |
|---|---|---|
| 1 | Definition | Is one variable just computed from the other? |
| 2 | Loop | Would the edge create a same-instant loop? |
| 3 | Link with controls | Does X still predict Y after Y's past and other causes? |
| 4 | Sign and delay | Up or down, and does the delay match? |
| 5 | Known drivers | Survives removing time of day, season, large-scale shear? |
| 6 | Storm count | Enough storms in this regime? |
| 7 | Footprint | Over what distance does X matter? (separate label) |
| 8 | Whole-graph | Do the graph's predicted independences still hold? |
| 9 | Established | Model experiment or validated law also supports it? |
| — | ONI monitor | Does the link track ENSO strength? → proposes a claim |
| — | Predictive value | Does it improve intensity prediction? (note only) |

The card shows pass / fail / n/a for each with a one-line recommendation. You make the call.

## Files

| File | Written by | Holds |
|---|---|---|
| `CONTEXT.md` | you | goal · nodes · regimes · pinned journals |
| `PROTOCOL.md` | you | rules · minimum storm counts · verdict rules |
| `decisions/` | you | one file per decision; `INDEX.md` rebuilt by script |
| `queue.yaml` | orchestrator (you set order) | open claims |
| `STATUS.md` | orchestrator | where things stand |
| `TRIED.md` | orchestrator | every claim and paper already processed |
| `LOG.md` | orchestrator | every run |
| `INBOX.md` | literature agent | proposed new nodes |
| `benchmarks.yaml` | literature agent (you approve) | datasets and equations |
| `graph.yaml` | script | the graph, from signed decisions only |
| `data/tmp/` | data script | raw downloads — delete after the initial build |
