# Test bench — reasoning and sources

Reference for writing the methodology. Each test lists what it asks, how it runs, when it passes,
what it cannot tell you, and the papers behind it.

**Status key:** **D** = decided by Allegra · **P** = proposed, not yet decided.
**Source basis:** **FT** = full text read · **FT-pre** = preprint full text read (published version may differ) ·
**ABS** = abstract only · **META** = metadata only (no content claimed).

---

## 1. Edge tiers (D)

| Tier | Requires | Implies |
|---|---|---|
| Supported | literature count + benchmark check | — |
| Tested | causal tests pass on your regime data, prediction written first | Supported |
| Established | agrees with a model experiment or a validated law | Supported + Tested |

- Every card lists the assumptions the verdict rests on, at every tier. (D)
- Paper count is a separate field, not a tier input. (P)
- Exact tier wording goes in `PROTOCOL.md`. (P)

**Why:** observational tests support causal claims only under stated assumptions [R19, ED12].
Model experiments and statistics check each other [K21]; statistics can overstate effects [BS21].

---

## 2. Corroboration search (D)

- Every new claim adds a queue item: "find other papers on X → Y".
- Search for supporting **and** contradicting papers.
- Count only independent papers: different group + different dataset or method.
- Count feeds "Supported" only. It never makes an edge "Tested".

---

## 3. Before testing (step 2, script)

| Item | Content | Read by test script? |
|---|---|---|
| Request | edge · lag window · data subset · control list | yes |
| Prediction | sign · lag range · footprint, if claim is true | no |

**Why predictions first:** keeps prediction and postdiction apart [N18].

**Worked example claim (invented):** SST raises RH ~5 h later, within ~200 km, in developing storms.
- Request: `SST → RH · lags 0–48 h · early-development storms · controls: [list]`
- Prediction: positive response, peak 2–8 h, strongest inside 200 km.

---

## 4. The tests

### T0 · Definition check
| | |
|---|---|
| Asks | Is one variable computed from the other, or both from the same input? |
| Runs | Check node formulas in `CONTEXT.md`. No statistics. |
| Result | Definition → no edge; node marked "computed". |
| Examples | Wind10 = √(u10² + v10²) · MSLP_tend = Δmsl/Δt |
| Why first | Determinism breaks conditional-independence tests (faithfulness fails) [R18 Ex. 6, R19, Y21]. |

### Cycle check
| | |
|---|---|
| Asks | Does the edge create a same-instant loop? |
| Runs | Graph check. No data. |
| Pass | No loop, or loop broken by a delay. Same-instant loop → you. |

### T2 · Existence
| | |
|---|---|
| Asks | Does past X still inform Y given Y's past and Y's other parents? |
| Runs | Partial correlation X(t−τ), Y(t), τ = 0–48 h. Controls: Y's past, Y's parents, X's parents. Multiple-lag correction. |
| Pass | Significant at ≥1 lag after correction. |
| Limit | Blind to drivers not in the control list. |
| Sources | PCMCI controls false links under autocorrelation; plain correlation does not [R19sa]. Memory inflates lagged regression [MB18]. |

### T1 · Sign and lag
| | |
|---|---|
| Runs | Same run as T2, read as response vs lag, with confidence band. |
| Pass | Sign matches; peak inside predicted lag range. |
| Card | This plot, with the paper's lag as a band. |

### Spurious-link check · Shared drivers
| | |
|---|---|
| Asks | Does the link vanish when shared drivers are controlled? |
| Runs | T1 + T2 again with drivers added: diurnal cycle, seasonal cycle, large-scale shear. (ENSO handled by regime split, §7.) |
| Pass | Link survives, same sign, similar lag. |
| Limit | Drivers not on the list stay assumptions on the card. See open item Q3. |
| Sources | Causal sufficiency assumed by all these tests [R19]; not necessarily met for TC intensity [G23]. Latent-confounder methods exist but still assume faithfulness [GR20]. |

### S · Footprint
| | |
|---|---|
| Runs | T1 with X averaged over rings: 0–100, 100–200, 200–400, 400–800 km. |
| Reads | Radius where response drops into noise. |
| Limit | Neighbouring rings are correlated → footprint edge is blurry. |
| Sources | Reduce-then-test is standard [N20]; grid vs reduced approaches both have weaknesses [T22]. |

### T3 · Predictive value (D: note only, not a tier input)
| | |
|---|---|
| Asks | Does Gee & Ravela predict intensity worse without this variable? |
| Runs | Refit without variable; compare skill on held-out storms. Intensity edges only. |
| Measures | Usefulness for prediction, **not** causation. |
| Use (D) | Card note, e.g. "causal: tested · predictive value: low". Helps decide whether a real link is worth including. Predicts well but fails causal tests → likely proxy for a missing node. |
| Limit | A proxy of the true cause can score well. Model trained on ERA5 2016–2020; untested > ~42 m/s [GR26]. |
| Sources | TC causal-discovery work validates on forecast skill, not causal truth [G26]. |

### T4 · Model intervention (stretch)
| | |
|---|---|
| Asks | If a model changes X and nothing else, does Y respond? |
| Strength | Intervention, not correlation. Only as good as the model. |
| Use | Required for "Established". |
| Sources | Statistics and model experiments as mutual cross-checks [K21]; statistics overstated effects vs model runs [BS21]. |

---

## 4b. Check list — quick reference (D)

Every check runs on every claim. The card shows pass / fail / n/a for each, plus a one-line recommendation. You decide.

| # | Check | Question it answers | Counts toward |
|---|---|---|---|
| 1 | Definition | Is one variable just computed from the other (e.g. wind speed from u, v)? | Tested |
| 2 | Loop | Would the edge create a same-instant loop? | Tested |
| 3 | Link with controls | Does X still predict Y after Y's own past and other known causes? | Tested |
| 4 | Sign and delay | Does Y go up or down, and does the delay match the claim? | Tested |
| 5 | Known drivers | Does the link survive removing time of day, season, large-scale shear? | Tested |
| 6 | Storm count | Enough storms in this regime to trust the tests? | Tested (gate) |
| 7 | Footprint | Over what distance from the centre does X matter? | separate label |
| 8 | Whole-graph | With the edge added, do the graph's predicted independences hold in the data? | Tested |
| 9 | Established | Model experiment or validated law (within range) also supports it? | Established |
| — | ONI monitor | Does link strength track ONI? → proposes a new claim for you | note |
| — | Predictive value (T3) | Does the variable improve intensity prediction? | note |

## 5. Calibration — before any test is used (synthetic system)

| Run | Setup | Test must |
|---|---|---|
| 1 | Edge X → Y built in, 5 h lag | Find ~5 h |
| 2 | Edge removed | Find nothing |
| 3 (P) | Edge removed + hidden shared driver | T2 may fail; spurious-link check must catch it |

- Fails calibration → test not used for that claim type; card says "untestable".
- **Sources:** synthetic ground truth recommended where real truth is scarce [R19, T22].
- **Concern:** Gee & Ravela is learned from ERA5 2016–2020 [GR26]. Testing on the same ERA5 years shares errors with the "known truth". (Open)

---

## 6. Regimes (D: verdict per regime)

| Regime type | Examples | Status |
|---|---|---|
| Storm stage | formation · early development · rapid intensification · neither — see §6b | D |
| Climate state | El Niño · La Niña · neutral | D (see §7) |

- **Why:** links can change sign, lag or strength between regimes; one pooled graph hides this [S20].

---

## 6b. Storm-stage definitions (D)

| Stage | Rule | Support |
|---|---|---|
| Formation (main stage of interest) | 120 h before first TD/TC record + HURDAT2 LO/DB/WV records | precursor window ≥ 72 h [DMW09, T13]; best-track genesis can be up to 2 days late [DMW09] |
| Early development | first TD/TC record → first 34 kt | genesis at 34 kt: 3 independent [T13, GR14, G25]; the span itself is a working definition — no paper defines it |
| Rapid intensification | ≥ 30 kt rise in max sustained wind over 24 h | 7 independent: NHC glossary, AOML/HRD, [KD03, F18, B19, BFL18, L22] |
| Neither | all other hours | — |

- Overlap: early development + RI → RI.
- Formation centre before the first record: extrapolated along early motion, flagged `centre_estimated`; wave-relative tracking later [DMW09].
- RI sensitivity: 25 · 35 · 40 kt/24 h [KDK10, LTSC16, L22]. Optional cross-check: rapid deepening ≥ 42 hPa/24 h [HT79, OR15, NWS glossary]; Atlantic pressure complete in HURDAT2 only from ~1990.
- HURDAT2 count (own, 1991–2025, n = 518 reaching TS): first record → 34 kt median 18 h, 90th percentile 54 h; 27% of storms start as LO/DB/WV.

## 6c. Nodes and data decided in planning (D)

| Item | Decision | Why |
|---|---|---|
| `u10`, `v10` | dropped as nodes | sign flips around a storm; ring averages cancel |
| `Wind10` | renamed `near_storm_wind` (ERA5) | not the same as official intensity; ERA5 underestimates TC intensity [H17] |
| `intensity` | added: HURDAT2 max sustained wind | official strength; target of Gee & Ravela links |
| Ocean data | Copernicus GLORYS12 (daily, 1/12°) for mixed-layer depth | needed by Gee & Ravela's ocean term [GR26]; ERA5 has no subsurface ocean |
| Wind direction claims | later: radial / tangential wind, not u, v | keeps meaning around a storm |
| Lag correction | Benjamini–Hochberg across 49 lags | real links span neighbouring lags; Bonferroni too strict; valid under positive dependence — checked in calibration |
| Significance | shuffle cause series between storms, aligned at first TD record, 1000× | hourly data are not independent; whole-storm shuffles keep persistence [R19sa] |

## 7. Climate state (ENSO) in the graph (D)

**Decision:** ENSO is a regime (split by phase), not a node and not a separate control.

| Item | Choice | Status |
|---|---|---|
| Role | regime: La Niña · neutral · El Niño | D |
| Node? | no — constant within a storm; no hourly lag to measure [S20] | D |
| Index | NOAA ONI as published | D |
| Within-storm anomalies | tests use each storm's departures from its own mean (one line of code) | P |
| Thin phases | Atlantic El Niño cases are few → expect "untestable"; storm count per cell checked automatically before testing | P |
| Card line | "assumes no other hidden driver within this phase" | D |
| ENSO strength | ONI value kept per storm; not used to build the graph | D |
| ONI monitor | script flags when a link's results track ONI strength → proposes a new claim → you accept or reject | D |
| Data storage | raw downloads in `data/tmp/` (deletable); small prepared table kept | D |

**Why a split also controls:** stratifying on ENSO phase is the standard adjustment for ENSO as a common driver [K21].
Regime method requires persistent, discrete regimes; still assumes no unobserved common cause within a regime [S20].

**Atlantic mechanism:** El Niño suppresses Atlantic TCs mainly via increased vertical shear [G84]; RH and shear both matter [C07].
La Niña is the favourable Atlantic phase.

**Index caution:** NOAA ONI has run up to ~0.4 °C warmer than a relative ONI — near the ±0.5 °C threshold [vO21].

**Two ENSO effects, kept apart:**
| Effect | Meaning | Caught by |
|---|---|---|
| Pushes both | X and Y both higher in one phase; no X→Y link | split + within-storm anomalies |
| Changes conditions | real X→Y link stronger/weaker/only present in one phase | split only |

Full search: `test-bench_enso-literature-search.md`. Stage searches: `design/literature/`.

## 8. Benchmarks — known concern

- Reanalyses underestimate TC intensity (10 m wind, MSLP); higher resolution does not reliably fix this [H17]. Predates ERA5.
- ERA5 TC environment still poorly resolved [S22].
- RI regime is the most affected. (Open: decision E.)

## 8b. Benchmark choice (D — decision E)

| Question | Decision | Why |
|---|---|---|
| Acceptable dataset | covers basin + years · documented accuracy · you approve · observed preferred, not required | few observed datasets cover hourly storm environments |
| ERA5 as benchmark? | no — ERA5 is the storm data, not the benchmark | ERA5 checking ERA5 is not independent |
| Benchmark now | IBTrACS (intensity) · approved published equations (relationships) | IBTrACS is observation-based, independent of ERA5 |
| Must cover the regime? | no — caveat on the card | requiring it would block most RI claims |
| Who approves | you, in `benchmarks.yaml` | (decided earlier) |

## 8c. Data roles (D — decision F)

| Question | Decision | Why |
|---|---|---|
| Overlap with known-answer model years (2016–2020) | allowed · noted on the card | that model only checks the tests work; excluding the years loses the best-observed storms |
| Benchmark source ≠ storm-data source | required (follows from E) | keeps the benchmark check independent |
| Storms for setting thresholds / minimum counts | small separate set, never used to test claims | tuning on tested storms inflates results |
| Which storms for that set | pre-2016 storms, where available (P) | not seen by the known-answer model |

## 8d. Data sources and storage (D)

| Item | Decision |
|---|---|
| Storm data, first build | ERA5 only (+ IBTrACS tracks, NOAA ONI) |
| Later builds | buoys (independent benchmark) · Argo (ocean heat) · HAFS (inner core; possible model-experiment source) |
| Raw downloads | `data/tmp/` in the repo (gitignored); kept until the initial build is done, then deleted |
| Prepared table | small; kept in the repo |

## 9. Reference laws — known concern

- Example law: surface drag τ = ρ C_D U².
- C_D reliably measured only below ~20 m/s; extrapolation to hurricane winds questioned [D04]. Classic source [P03] is META only.
- A same-instant closure has no lag; T0 may flag it as definition-like. (Open: decision B.)

---

## 10. Open decisions

| # | Decision | Status |
|---|---|---|
| A | What "certified" means | D: tiered, cumulative |
| B | Can a reference law assert an edge? | D: no — never adds an edge alone; counts toward "Established" only inside its validated range |
| C | Hidden-confounder handling | D: known-driver check required for "Tested"; latent-driver test optional unless synthetic hidden-driver run shows the check fails |
| D | Tests required per tier | D: run every check, show pass/fail + one-line recommendation, human decides (no auto-blocking); footprint = separate label, not required for "Tested"; "Established" = model experiment OR validated law in range; T3 excluded |
| E | Benchmark choice criteria | D: see §8b |
| F | Where empirical data enters; one dataset in two roles | D: see §8c |
| — | ENSO as control vs regime | D: regime (§7) |

---

## References

| Key | Reference | DOI | Basis |
|---|---|---|---|
| R19 | Runge et al. 2019, Inferring causation from time series in Earth system sciences, *Nat. Commun.* | 10.1038/s41467-019-10105-3 | FT |
| R18 | Runge 2018, Causal network reconstruction from time series, *Chaos* | 10.1063/1.5025050 | FT |
| R19sa | Runge et al. 2019, Detecting and quantifying causal associations…, *Sci. Adv.* | 10.1126/sciadv.aau4996 | FT-pre |
| ED12 | Ebert-Uphoff & Deng 2012, Causal discovery for climate research…, *J. Climate* | 10.1175/jcli-d-11-00387.1 | ABS |
| MB18 | McGraw & Barnes 2018, Memory matters, *J. Climate* | 10.1175/jcli-d-17-0334.1 | ABS |
| Y21 | Yang et al. 2021, Causal discovery in linear SCMs with deterministic relations (preprint) | 10.48550/arXiv.2111.00341 | FT-pre |
| T22 | Tibau et al. 2022, Spatiotemporal stochastic climate model for benchmarking…, *Env. Data Sci.* | 10.1017/eds.2022.11 | FT |
| GR20 | Gerhardus & Runge 2020, LPCMCI (preprint) — built for higher recall than older latent-confounder methods; cost vs standard tests unmeasured | 10.48550/arXiv.2007.01884 | FT-pre |
| S20 | Saggioro et al. 2020, Reconstructing regime-dependent causal relationships, *Chaos* | 10.1063/5.0020538 | FT-pre |
| K21 | Kretschmer et al. 2021, Quantifying causal pathways of teleconnections, *BAMS* | 10.1175/bams-d-20-0117.1 | FT |
| BS21 | Blackport & Screen 2021, Observed statistical connections overestimate…, *J. Climate* | 10.1175/jcli-d-20-0293.1 | ABS |
| P03 | Powell et al. 2003, Reduced drag coefficient for high wind speeds in TCs, *Nature* | 10.1038/nature01481 | META |
| D04 | Donelan et al. 2004, Limiting aerodynamic roughness of the ocean…, *GRL* | 10.1029/2004gl019460 | ABS |
| GR26 | Gee & Ravela 2026, Learning a stochastic differential equation model of TC intensification (preprint) | 10.48550/arXiv.2601.08116 | FT-pre |
| H17 | Hodges et al. 2017, How well are TCs represented in reanalysis datasets?, *J. Climate* | 10.1175/jcli-d-16-0557.1 | FT |
| S22 | Slocum et al. 2022, Does ERA5 mark a new era…, *J. Climate* | 10.1175/jcli-d-22-0127.1 | ABS |
| N18 | Nosek et al. 2018, The preregistration revolution, *PNAS* | 10.1073/pnas.1708274114 | FT-pre |
| G23 | Ganesh et al. 2023, Selecting robust features… multidata causal discovery, *Env. Data Sci.* | 10.1017/eds.2023.21 | FT |
| G26 | Ganesh et al. 2026, Multidata causal discovery for statistical hurricane intensity forecasting, *WAF* | 10.1175/waf-d-25-0208.1 | FT-pre |
| G84 | Gray 1984, Atlantic seasonal hurricane frequency Part I: El Niño and QBO, *MWR* (read: 1983 CSU report version) | 10.1175/1520-0493(1984)112<1649:ASHFPI>2.0.CO;2 | FT-pre |
| C07 | Camargo, Emanuel & Sobel 2007, Genesis potential index and ENSO effects on TC genesis, *J. Climate* | 10.1175/JCLI4282.1 | FT |
| vO21 | van Oldenborgh et al. 2021, Defining El Niño indices in a warming climate, *ERL* | 10.1088/1748-9326/abe9ed | FT |
| DC20 | Di Capua et al. 2020, Tropical and mid-latitude teleconnections… causal effect network, *Earth Syst. Dynam.* | 10.5194/esd-11-17-2020 | FT |
| K16 | Kretschmer et al. 2016, Causal effect networks… Arctic drivers, *J. Climate* (accepted manuscript) | 10.1175/JCLI-D-15-0654.1 | FT-pre |
| DMW09 | Dunkerton, Montgomery & Wang 2009, Tropical cyclogenesis in a tropical wave critical layer, *ACP* | 10.5194/acp-9-5587-2009 | FT |
| T13 | Tory et al. 2013, *ACP* | 10.5194/acp-13-2115-2013 | FT |
| GR14 | Gjorgjievska & Raymond 2014, *ACP* | 10.5194/acp-14-3065-2014 | FT |
| G25 | Gao et al. 2025, *Nat. Commun.* | 10.1038/s41467-025-56433-5 | FT-pre |
| KD03 | Kaplan & DeMaria 2003, Large-scale characteristics of RI TCs in the North Atlantic, *WAF* | 10.1175/1520-0434(2003)018<1093:lcorit>2.0.co;2 | ABS |
| KDK10 | Kaplan, DeMaria & Knaff 2010, Revised RI index, *WAF* | 10.1175/2009waf2222280.1 | ABS |
| F18 | Fudeyasu, Ito & Miyamoto 2018, RI over the WNP, *J. Climate* | 10.1175/jcli-d-17-0653.1 | ABS |
| B19 | Bhatia et al. 2019, Recent increases in TC intensification rates, *Nat. Commun.* | 10.1038/s41467-019-08471-z | FT |
| BFL18 | Balaguru, Foltz & Leung 2018, Increasing RI in the tropical Atlantic, *GRL* | 10.1029/2018gl077597 | FT |
| L22 | Li, Tang, Toumi & Wang 2022, Revisiting the definition of RI, *JGR Atmos.* | 10.1029/2022jd036870 | FT-pre |
| LTSC16 | Lee, Tippett, Sobel & Camargo 2016, RI and bimodal intensity, *Nat. Commun.* | 10.1038/ncomms10625 | FT |
| HT79 | Holliday & Thompson 1979, Rapidly intensifying typhoons, *MWR* | 10.1175/1520-0493(1979)107<1022:ccorit>2.0.co;2 | ABS |
| OR15 | Oropeza & Raga 2015, Rapid deepening… NE tropical Pacific, *Atmósfera* | 10.20937/atm.2015.28.01.03 | FT |
| NHC | NHC glossary — https://www.nhc.noaa.gov/aboutgloss.shtml | — | web |
| N20 | Nowack et al. 2020, Causal networks for climate model evaluation…, *Nat. Commun.* | 10.1038/s41467-020-15195-y | FT |

**To read (attach PDFs):** P03 (highest priority), D04, MB18, ED12, BS21, S22, and the recent review
Runge et al. 2023, *Nat. Rev. Earth Environ.*, 10.1038/s43017-023-00431-y (META).

Full search output: `test-bench_literature-search.md` (same folder).
