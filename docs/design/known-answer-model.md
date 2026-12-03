# Design E — Known-answer model plan (DRAFT)

Port to `ceiba/docs/design/known-answer-model.md`.

## What the paper gives (Gee & Ravela, arXiv:2601.08116v3, full text read)

| Item | Found in paper |
|---|---|
| Equation | `dv' = (10 polynomial terms) dτ + σ'(v') dW`, τ = 6 h (Eq. 6) |
| Coefficients | all 10 in Table 1 |
| Inputs | intensity v, potential intensity Vp, ocean damping α, mid-level entropy deficit χ, shear S |
| α | `α = 1 − 0.87 exp(−z/v)`; z from mixed-layer depth, translation speed, Vp (Eqs. 1–2) |
| Scaling | v/50 m s⁻¹, Vp/50 m s⁻¹, χ/2 J K⁻¹ kg⁻¹, S/10 m s⁻¹ (Eq. 4) |
| Noise | σ(v) = 0.110 v + 0.229 m s⁻¹ — calibrated only below 42 m s⁻¹ |
| Training | IBTrACS + ERA5, Northern Hemisphere, 2016–2020 |
| Code | "available from github.mit.edu/essg/DOLMa, reach out to the authors to request access" |

The equation and coefficients are fully published, so the model can be rebuilt from the paper without their code.

## What the model can and cannot plant

| Can | Cannot |
|---|---|
| Links **into intensity** from Vp, α, χ, S, with known form | links among environment variables (e.g. sst → msl) |
| Exact timing (6 h step, any resolution) | hourly environment physics |
| Removing a link (set its terms to zero) | |

So for checks on environment-to-environment edges, the "made-up storms" need a second, simple generator.

## Proposed build

| Part | What | Purpose |
|---|---|---|
| E1 · Intensity generator | Gee & Ravela Eq. 6 + Table 1, driven by environment series | plants physically realistic links into intensity |
| E2 · Environment generator | simple linear model: each node = its own past + chosen parents at chosen lags + noise | plants any link, sign, lag; can add a hidden driver of two nodes |
| E3 · Storm builder | runs E2 then E1 for N storms, writes the same `storm_table.parquet` format | checks run on it unchanged |

E2 is the general-purpose answer key; E1 adds realism for the intensity edges.
