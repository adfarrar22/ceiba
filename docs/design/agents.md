# Design C — Ceiba subagent rules (DRAFT)

Port to `ceiba/.pi/agents/` and `ceiba/docs/design/agents.md`. Status: **D** decided · **R** recommended, awaiting approval.

## Agents

| Agent | Type | Model | Skill | Status |
|---|---|---|---|---|
| Orchestrator | main session | Sonnet 5.5 · medium | — | D |
| Literature agent | pi subagent profile `ceiba-literature` | Sonnet 5.5 · high | `literature-search` (+ ceiba extension) | R |
| Test step | **plain script**, no AI — reads only `test_request.yaml` + storm table | — | — | D |

## Literature agent = existing skill + a ceiba extension

The global `literature-search` skill already does: journal + arXiv search, DOI for every reference, full-text reading,
abstract-only flagging, AMS-403 handling. The ceiba profile loads that skill every launch and adds a ceiba-only
extension. General improvements go into the skill itself; ceiba-specific rules stay in the extension.

| Rule | Where | Status |
|---|---|---|
| Abstract-only → no claims extracted; DOI sent to you → you add the PDF to `papers/to-scan/` or reject | skill (general) | D |
| Every claim: page + exact quote | extension | D |
| Output is `claims.yaml` fields (Design A), not a reference list | extension | D |
| Corroboration search per claim: agreeing **and** disagreeing; count independent papers | extension | D |
| Equations → claims; `direction_stated: false` if no direction | extension | D |
| Writes only `claims.yaml`, `INBOX.md`, candidate rows of `benchmarks.yaml` | extension | D |
| New claims from a corroborating paper queued before the paper is logged in `TRIED.md` | extension | D |
| ≤ 3 new claims per search · ≤ 20 papers · ≤ 30 min per run | extension | D |
| Pinned sources come from `CONTEXT.md`, not hard-coded | extension | R |
| Preprint second pass (below) | skill (general) | R |

### Profile sketch — `ceiba/.pi/agents/ceiba-literature.md`
```markdown
---
name: ceiba-literature
description: Ceiba literature agent. Extracts claims from papers into claims.yaml.
tools: read, write, bash
model: bedrock/claude-sonnet-5-5
thinking: high
inheritSkills: false
skills: literature-search
---
Follow the literature-search skill. Then follow docs/design/literature-extension.md:
read CONTEXT.md and PROTOCOL.md first; write only the files PROTOCOL.md §1 allows;
output claims in the claims.yaml format; stop at the PROTOCOL.md §2 limits.
```

## arXiv second pass — options

| Option | How | Cost |
|---|---|---|
| (a) Published-version check | look up a journal version; if found, use it and its DOI | one lookup |
| (b) Citation check | how many independent papers cite it | one lookup; unfair to new papers |
| (c) Author check | author has peer-reviewed papers in the pinned journals | one lookup |
| (d) Method check on the card | card shows "preprint — not peer reviewed"; you judge | no lookup, your time |
| (e) Combination | (a), else (c), else flag with (d) | up to two lookups |
