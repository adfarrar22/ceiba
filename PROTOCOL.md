# PROTOCOL.md

Human-only. Agents and scripts follow it; they never write to it. Unsigned sections are drafts and must not be used.

How to use this template: each section says what format to use, what to include, and gives a sentence pattern and an
example. Pre-filled sections came out of planning — check them before signing. Replace every `TO FILL`.

Writing rule for the whole file: one rule per bullet. Each rule must be checkable — someone reading a log could say
"followed" or "broken". Pattern: "**`<who>`** `<must | must not | may>` `<action>` `<condition>`."

---

## 1. Roles  *(pre-filled — check)*

Format: bullets, one rule each, using the pattern above.

- **Literature agent** must only extract claims; it must not judge whether a claim is true.
- **Literature agent** must give a page number and an exact quote for every claim.
- **Literature agent** may write only to `claims.yaml`, `INBOX.md` and candidate rows of `benchmarks.yaml`.
- **Orchestrator** must read `STATUS.md` before every run and must make no science calls.
- **Test script** must not read `predictions/`, papers, `TRIED.md` or `decisions/`.
- **No agent** may write to `CONTEXT.md`, `PROTOCOL.md`, `decisions/` or `graph.yaml`.

Sign-off: ______ (date)

## 2. Stop rules and limits  *(pre-filled — check)*

Format: table. Numbers only, plus what happens when the limit is hit.

| Limit | Value | When hit |
|---|---|---|
| Claims in testing at once | 3 | queue waits |
| New claims per search | 3 | search stops, claims go to corroboration |
| Papers read per run | 20 | run stops and reports |
| Time per run | 30 min | run stops and reports |
| Papers with abstract only | — | DOI sent to you; no claims extracted |

Sign-off: ______ (date)

## 3. Ask-first list  *(pre-filled — check)*

Format: bullets. Pattern: "Ask before `<action>`."

- Ask before adding or removing a node.
- Ask before changing a regime definition or a dataset's role.
- Ask before using a check that has not passed calibration.
- Ask before keeping a paper from outside the pinned sources.

Sign-off: ______ (date)

## 4. Tiers  *(pre-filled — check)*

Format: table. The "Requires" column must name checks from §6 by number.

| Tier | Requires | Includes |
|---|---|---|
| supported | ≥ 1 independent paper with matching scope · benchmark check not failed | — |
| tested | supported + checks 1–6 and 8 pass in the regime, against the prediction written first | supported |
| established | tested + check 9 (model experiment, or validated law within its range) | supported + tested |

Paper count is shown separately: ≥ 3 independent = good · ≥ 5 = strong.

Sign-off: ______ (date)

## 5. Source rules  *(pre-filled — check)*

Format: bullets, one rule each.

- **Independent** means a different research group **and** a different dataset or method.
- **Preprints (arXiv):** use the published version if one exists; else check the authors have peer-reviewed papers in the pinned journals; else flag "not peer reviewed" on the card.
- **Abstract only:** no claims extracted; DOI sent to you; you add the PDF to `papers/to-scan/` or reject.
- **Web pages:** one agency counts as one independent source.

Sign-off: ______ (date)

## 6. Checks and recommendation rules

Format: table, one row per check. "Recommend" column: what the card's one-line recommendation says when this check
fails. Pattern: "`<accept | reject | ask>` — `<reason in ≤ 8 words>`".

| # | Check | Recommend if it fails |
|---|---|---|
| 1 | Definition | reject — variable is computed, not caused |
| 2 | Loop | ask — creates a same-instant loop |
| 3 | Link with controls | reject — no link after controls |
| 4 | Sign and delay | ask — sign or delay disagrees with claim |
| 5 | Known drivers | reject — explained by a shared driver |
| 6 | Storm count | untestable — too few storms |
| 7 | Footprint | (label only) |
| 8 | Whole-graph | ask — graph's predicted independences fail |
| 9 | Established | (tier only) |

Minimum storm count per check: TO FILL after calibration.

| Check | Minimum storms |
|---|---|
| 3 | TO FILL |
| 4 | TO FILL |
| 5 | TO FILL |
| 7 | TO FILL |
| 8 | TO FILL |

Sign-off: ______ (date)

## 7. How to run  *(from the old HANDOFF.md — TO FILL as the code exists)*

Format: numbered steps. One command per step, in a code block.

1. TO FILL

Sign-off: ______ (date)

---

## Read-back record

| Section | Agent's restatement (one sentence) | Worked example | Matches? (you) |
|---|---|---|---|
| | | | |
