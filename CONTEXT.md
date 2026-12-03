# CONTEXT.md

Human-only. Agents read it and never write to it. Unsigned sections are drafts and agents must not use them.

How to use this template: each section says what format to use, what to include, and gives a sentence pattern and an
example. Replace every `TO FILL` block. Delete the guidance lines once a section is done. Pre-filled sections came out of
planning — check them before signing.

---

## 1. Goal  *(pre-filled — check)*

Format: table, one row per field. Short phrases, no paragraphs.

| Field | Value |
|---|---|
| Title | Ceiba: Agentic Literature-to-Graph Experiments for Storm Formation and Intensification |
| What | Modular experimental system for building a causal graph from literature results |
| How | Extract claims from papers; test each claim against storm data and against graph rules |
| Graph rules | no loops · d-separation respected · conditional independences consistent with the data |
| Science | the graph's variables and structure represent the physics accurately and are well organised |
| Not | the system never learns the graph from data; data only checks claims papers make |
| Output | `graph.yaml`, read by the DAG-GP model (Yagrumo); never edited by it |

Sign-off: ______ (date)

## 2. Scope  *(pre-filled — check)*

Format: table.

| Field | Value |
|---|---|
| Basin | North Atlantic — storms affecting the Caribbean |
| Years | TO FILL — e.g. "1990–2023" |
| Later | other basins (e.g. parts of the Pacific) |

Sign-off: ______ (date)

## 3. Regimes

Format: one table per regime type. One row per value. The "Rule" column must be something a script can apply with no judgement.

Pattern for a rule: "`<variable>` `<comparison>` `<threshold>` over `<time window>`".

### 3a. Storm stage  *(pre-filled — check)*
| Value | Rule | Source |
|---|---|---|
| formation | the 120 h before the first TD/TC record, plus HURDAT2 LO · DB · WV records | Dunkerton et al. 2009 (10.5194/acp-9-5587-2009); Tory et al. 2013 (10.5194/acp-13-2115-2013) |
| early_development | first TD/TC record → first 34 kt record (working definition — no paper defines this span) | genesis at 34 kt: Tory 2013; Gjorgjievska & Raymond 2014 (10.5194/acp-14-3065-2014); Gao et al. 2025 (10.1038/s41467-025-56433-5) |
| rapid_intensification | max sustained wind rises ≥ 30 kt in the next 24 h | NHC glossary; Kaplan & DeMaria 2003 (10.1175/1520-0434(2003)018<1093:LCORIT>2.0.CO;2) + 5 more — see literature/ |
| neither | every storm-hour not in the rows above | — |

Overlap: early development + RI → RI. Formation hours with no best-track centre are flagged `centre_estimated`.

### 3b. ENSO phase  *(pre-filled — check)*
| Value | Rule | Source |
|---|---|---|
| el_nino | NOAA ONI ≥ +0.5 for the season centred on the storm's genesis month | NOAA CPC |
| la_nina | NOAA ONI ≤ −0.5 for that season | NOAA CPC |
| neutral | otherwise | NOAA CPC |

Sign-off: ______ (date)

## 4. Nodes — TO FILL

Format: one table row per node. Every column filled. Keep "Meaning" to one short phrase.

Include for each node:
- **name** — the exact name used in `graph.yaml` and the storm table (lowercase, no spaces)
- **meaning** — what it is physically, one phrase
- **units**
- **from** — dataset and variable (e.g. "ERA5 `sst`")
- **level / summary** — height or pressure level, and which rings are kept
- **computed from** — other nodes it is calculated from, or "—". Filled means the definition check will block causal edges into it.

| name | meaning | units | from | level / summary | computed from |
|---|---|---|---|---|---|
| sst | sea surface temperature | K | ERA5 `sst` | surface · all rings | — |
| intensity | official storm strength | kt | HURDAT2 max sustained wind | storm · — | — |
| near_storm_wind | 10 m wind speed around the storm | m s⁻¹ | ERA5 `u10`, `v10` → speed | 10 m · all rings | — |
| mixed_layer_depth | depth of the warm surface ocean layer | m | GLORYS12 | ocean · all rings | — |
| TO FILL | | | | | |

Sign-off: ______ (date)

## 5. Definitions — TO FILL

Format: bullets. One term per bullet. Pattern: "**term** — what it means here, in one sentence (source DOI if any)."

Include any word that papers use differently (e.g. shear layers, "intensity", "environment").

- **vertical wind shear** — TO FILL, e.g. "magnitude of the 200–850 hPa wind difference averaged over the 200–800 km ring (DOI)."

Sign-off: ______ (date)

## 6. Pinned sources  *(pre-filled — check)*

Format: table. Papers from anywhere else get a triage card.

| Source | Kind | Extra rule |
|---|---|---|
| Nature | journal | — |
| BAMS | journal | — |
| Weather and Forecasting | journal | — |
| Monthly Weather Review | journal | — |
| J. Atmospheric Sciences | journal | — |
| J. Climate | journal | — |
| SIAM journals | journal | — |
| PNAS Nexus | journal | — |
| arXiv | preprint server | second pass: published version? → author record? → flag on card |

### Web sources
| Domain | Rule |
|---|---|
| nhc.noaa.gov · weather.gov · noaa.gov (incl. aoml, cpc) · nasa.gov | quote verbatim with URL + fetch date; save a dated copy in `papers/web/`; one agency = one independent source; unfetchable → URL sent to you |

Sign-off: ______ (date)

---

## Read-back record

Filled by the agent during set-up, checked by you. One row per section.

| Section | Agent's restatement (one sentence) | Worked example | Matches? (you) |
|---|---|---|---|
| | | | |
