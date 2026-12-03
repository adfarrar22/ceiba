# Design A — File formats and numbers (DRAFT)

Port to `ceiba/docs/design/file-formats.md`. Every script and agent reads and writes these exact fields.
Status key: **D** decided · **R** recommended default, awaiting your approval · **YOU** your science call.

---

## 1. Numbers

| Item | Value | Status | Why |
|---|---|---|---|
| Time step of storm table | 1 hour | D | ERA5 is hourly; IBTrACS track interpolated to hourly |
| Lag window | 0–48 h, every hour | D | from test-bench reasoning |
| Box around storm | ±8° lat/lon | D | covers the 800 km outer ring |
| Rings (km from centre) | 0–100 · 100–200 · 200–400 · 400–800 | D | footprint check |
| Time window per storm | 5 days (120 h) before the first tropical-depression record → last record | D | covers the pre-genesis precursor (≥72 h supported) plus the 48 h lag reach |
| Significance level | 0.05 | D | standard |
| Many-lags correction | false discovery rate (Benjamini–Hochberg) across the 49 lags | D | Bonferroni over 49 lags would miss most real links |
| Significance method | shuffle the cause variable between storms (storms aligned at first TD record), 1000 shuffles | D | keeps each storm's own memory intact, so autocorrelation can't fake significance |
| ENSO phase per storm | NOAA ONI for the 3-month season centred on the storm's genesis month | D | one label per storm |
| ONI thresholds | ≥ +0.5 El Niño · ≤ −0.5 La Niña · else neutral | D | NOAA |
| Known-driver controls | hour of day · day of year · large-scale shear (200–850 hPa, 200–800 km ring) | D | from decision C; ENSO handled by regime split + within-storm deviations |
| Within-storm deviations | subtract each storm's own mean before every statistical check | D | |
| Max claims in testing | 3 | D | |
| Literature run limits | ≤ 20 papers read · ≤ 30 min per run | D | |
| Storm stages | formation · early development · rapid intensification · neither | D | see §2 |

## 2. Storm-stage definitions (D — from literature searches, see `literature/`)

| Stage | Rule | Support |
|---|---|---|
| Formation (main stage of interest) | the 120 h before the first TD/TC record, plus any HURDAT2 LO · DB · WV records | precursor window ≥ 72 h: Dunkerton et al. 2009, Tory et al. 2013 (full text) |
| Early development | first TD/TC record → first 34 kt (tropical-storm) record | genesis-at-34 kt: 3 independent (full text); "early development" as a span: own operational choice — no paper defines it |
| Rapid intensification | max sustained wind rises ≥ 30 kt in the next 24 h | 7 independent sources incl. NHC glossary; origin Kaplan & DeMaria 2003 |
| Neither | every other storm-hour | — |

Sensitivity runs: RI at 25 · 35 · 40 kt / 24 h. Optional cross-check: rapid deepening ≥ 42 hPa / 24 h (pressure; reliable in HURDAT2 from ~1990).

Each storm-hour gets exactly one stage label. If an hour is both early development and RI, it is labelled RI.

**Centre before the first record:** extrapolated back along the storm's motion at its first record; those hours carry `centre_estimated: true`. Wave-relative tracking is a later build.

---

## 2b. Data sources (D)

| Data | Source | Gives |
|---|---|---|
| Atmosphere | ERA5 (Copernicus CDS), hourly | environment nodes, ring-averaged |
| Ocean | Copernicus GLORYS12, daily, 1/12° | mixed-layer depth (for Gee & Ravela); ocean heat content later. Variables and coverage to confirm in RAMA-5 |
| Track + intensity | HURDAT2 / IBTrACS | centre, status, `intensity` |
| ENSO | NOAA ONI | `enso_phase`, `oni` |

## 3. Files

### `storms.yaml` — you write; script fills the `auto` fields
```yaml
- storm_id: AL152017        # IBTrACS / ATCF id
  name: MARIA
  year: 2017
  role: test                 # test | threshold  (threshold = used only to set minimum counts, never to test claims)
  stages: [early_development, rapid_intensification]
  auto:
    genesis_time: 2017-09-16T12:00Z
    oni: -0.6
    enso_phase: la_nina      # la_nina | neutral | el_nino
```

### `data/prepared/storm_table.parquet` — data script writes
One row per storm-hour.

| Column | Meaning |
|---|---|
| `storm_id`, `time` (UTC), `hour_of_storm` | keys |
| `lat`, `lon` | storm centre (IBTrACS, interpolated to hourly) |
| `stage`, `enso_phase`, `oni` | labels (`stage`: formation · early_development · rapid_intensification · neither) |
| `centre_estimated` | true for formation hours with no best-track centre |
| `hour_of_day`, `day_of_year` | known-driver controls |
| `<node>__r0_100`, `<node>__r100_200`, `<node>__r200_400`, `<node>__r400_800` | ring averages, one set per node in `CONTEXT.md` |
| `intensity` | best-track maximum sustained wind (HURDAT2), interpolated to hourly |
| ocean columns | from Copernicus GLORYS12, daily, held constant through each day |

### `claims.yaml` — literature agent writes
```yaml
- claim_id: C-0007
  edge: {from: sst, to: msl}
  kind: paper              # paper | equation | current_graph | our_data
  fields:                  # null = the paper does not say
    exists: true
    sign: "-"              # "+" | "-" | null
    lag_h: {value: 6, low: 3, high: 12}
    footprint_km: {value: 200}
    scope: {basin: atlantic, stage: early_development, enso: any, notes: "..."}
  direction_stated: true   # false → cannot support an edge
  source:
    doi: 10.xxxx/xxxx
    title: "..."
    year: 2019
    venue: "J. Climate"
    preprint: false
    published_version_doi: null
  evidence:
    page: 7
    quote: "exact sentence from the paper"
    method: observational  # observational | model_experiment | theory | equation | review
  basis: full_text         # full_text only; abstract-only papers go to you, not into this file
  quote_check: pending     # pending | pass | fail  (script)
```

### `queue.yaml` — orchestrator writes, you set `priority`
```yaml
- qid: Q-0012
  claim_id: C-0007
  question: "sst → msl : exists · sign · lag"
  priority: 1
  status: waiting          # waiting | searching | testing | card | decided | untestable
  added_by: current_graph  # current_graph | node_pair | paper | oni_monitor | you
  added: 2026-12-03
```

### `test_request.yaml` — plan script writes; test script reads
```yaml
request_id: R-0031
claim_id: C-0007
edge: {from: sst, to: msl}
lag_window_h: [0, 48]
regimes:
  - {stage: early_development, enso: la_nina, n_storms: 23}
  - {stage: early_development, enso: el_nino, n_storms: 4, skip: "below minimum (15)"}
controls: [msl_past, parents_of_msl, parents_of_sst, hour_of_day, day_of_year, shear]
rings: [r0_100, r100_200, r200_400, r400_800]
table: data/prepared/storm_table.parquet
```

### `predictions/R-0031.yaml` — plan script writes; **the test script never reads it**
```yaml
request_id: R-0031
sign: "-"
lag_range_h: [3, 12]
footprint_km: 200
```

### `results/R-0031/result.json` — test script writes
```json
{
  "request_id": "R-0031",
  "regimes": [
    {"stage": "early_development", "enso": "la_nina", "n_storms": 23,
     "checks": [
       {"check": "definition", "status": "pass"},
       {"check": "link", "status": "pass", "lags_significant_h": [4,5,6,7]},
       {"check": "sign_delay", "status": "pass", "sign": "-", "peak_lag_h": 6},
       {"check": "known_drivers", "status": "pass"},
       {"check": "storm_count", "status": "pass"},
       {"check": "footprint", "status": "pass", "reach_km": 200},
       {"check": "whole_graph", "status": "fail", "violations": ["..."]}
     ],
     "notes": {"oni_monitor": null, "predictive_value": "low"},
     "plots": ["lag_response.png"]}
  ]
}
```
`status` is one of `pass | fail | na | untestable`.

### `decisions/E-0007.md` — you write (card pre-fills the template)
```yaml
---
decision_id: E-0007
claim_id: C-0007
edge: {from: sst, to: msl}
verdicts:
  - {stage: early_development, enso: la_nina, verdict: accept, tier: tested, lag_h: 6, footprint_km: 200}
  - {stage: early_development, enso: el_nino, verdict: untestable}
recommendation_followed: true
date: 2026-12-10
---
Reason: one or two sentences.
```
`verdict` is one of `accept | reject | untestable`.

### `graph.yaml` — script writes from signed decisions only
```yaml
nodes:
  - {name: intensity, units: kt, source: HURDAT2}
  - {name: near_storm_wind, units: m s-1, source: ERA5 10 m wind speed}
  - {name: example_computed, computed_from: [a, b]}   # computed → no causal edges into it
edges:
  - {from: sst, to: msl, lag_h: 6, footprint_km: 200, tier: tested,
     regimes: [{stage: early_development, enso: la_nina}], decision: E-0007}
```

### `benchmarks.yaml` — literature agent adds; you change `status`
```yaml
- bench_id: B-003
  name: "Gee & Ravela intensity equation"
  kind: equation            # dataset | equation
  use_as: [benchmark, claim_source]   # see §4
  status: candidate         # candidate | vetted | in_use
  covers: {nodes: [Vp, shear, intensity], basin: north_hemisphere, years: [2016, 2020]}
  validated_range: "intensity < 42 m/s"
  source_doi: 10.48550/arXiv.2601.08116
```

### Append-only logs (one table row per entry)
| File | Columns |
|---|---|
| `TRIED.md` | date · claim_id or DOI · what was done · outcome |
| `INBOX.md` | date · proposed node · meaning · source DOI + page · status (open/accepted/rejected) |
| `LOG.md` | timestamp · step · actor · input · output · note |
| `decisions/INDEX.md` | rebuilt by script: decision_id · edge · verdicts · date |

---

## 4. One equation, two uses

An equation can be a **claim source** (it says X affects Y) and a **benchmark** (a yardstick for checking data or tests).

| Rule | Why |
|---|---|
| One record in `benchmarks.yaml` with `use_as` listing both | one place to look |
| An equation's own claims are never tested against that same equation | circular |
| As a benchmark it can count toward "established" only inside `validated_range` | decision B |
