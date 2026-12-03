# Literature search: test bench for causal edges between TC variables

Basis: **FT** = full text read in this run; **FT-pre** = I read the arXiv/preprint version, and the published version may differ; **ABS** = abstract only; **META** = metadata only (Crossref/OpenAlex returned no abstract). Every DOI below came back from Crossref, OpenAlex or arXiv in this run.

## 1. What causal discovery from observational time series can establish, and what it assumes
- **Runge J, Bathiany S, Bollt E, Camps-Valls G, Coumou D, et al. (2019).** Inferring causation from time series in Earth system sciences. *Nature Communications* 10. DOI 10.1038/s41467-019-10105-3. Journal. **FT** (repository copy). States the assumptions (causal sufficiency, Markov, faithfulness, stationarity) and lists autocorrelation, time delays, nonlinearity, state dependence and determinism as the main ways these methods fail on Earth-system data.
- **Runge J (2018).** Causal network reconstruction from time series: From theoretical assumptions to practical estimation. *Chaos* 28. DOI 10.1063/1.5025050. Journal. **FT** (DLR repository copy). Walks through each assumption with a worked example of how it fails. Useful as the checklist the bench should test against.
- **Ebert-Uphoff I, Deng Y (2012).** Causal discovery for climate research using graphical models. *J. Climate* 25, 5648–5665. DOI 10.1175/jcli-d-11-00387.1. Journal. **ABS**. Says constraint-based discovery produces causal *hypotheses*. In their case, strong simultaneous coupling made two modes (WPO and EPO) impossible to tell apart as cause or effect.

## 2. Lagged conditional-independence tests vs lagged correlation / bivariate Granger
- **Runge J, Nowack P, Kretschmer M, Flaxman S, Sejdinovic D (2019).** Detecting and quantifying causal associations in large nonlinear time series datasets. *Science Advances* 5, eaau4996. DOI 10.1126/sciadv.aau4996 (arXiv 1702.07007). Journal. **FT-pre**. PCMCI conditions on the estimated parents of both variables. Correlation and full conditioning (FullCI) give more spurious links as autocorrelation rises, and PCMCI controls false positives. The guarantees assume sufficiency, faithfulness and stationarity.
- **McGraw MC, Barnes EA (2018).** Memory matters: A case for Granger causality in climate variability studies. *J. Climate* 31, 3289–3300. DOI 10.1175/jcli-d-17-0334.1. Journal. **ABS**. Warns that lagged linear regression finds too many significant links when variables have strong memory. Granger analysis, which accounts for that memory, avoids this.

## 3. Deterministic and definitional relationships as a failure mode
- **Runge J (2018)** *Chaos*, DOI 10.1063/1.5025050. **FT**. "Example 6 (Determinism)" shows that if X = f(Z), then X ⊥ Y | Z even when Y depends on X, so determinism breaks faithfulness. Runge suggests not treating X as an autonomous causal variable. This applies directly to |V| = f(u,v) and to a tendency computed from the variable itself.
- **Runge et al. (2019)** *Nat. Commun.*, DOI 10.1038/s41467-019-10105-3. **FT**. Variables in model output can be "deterministically related via a set of equations, which poses a serious problem for many, but not all, causal methods".
- **Yang Y, Nafea M, Ghassami A, Kiyavash N (2021/2022).** Causal discovery in linear structural causal models with deterministic relations. arXiv:2111.00341, DOI 10.48550/arXiv.2111.00341. **Preprint** (accepted at CLeaR 2022 according to the PDF; I found no journal DOI). **FT-pre**. Says almost all prior identifiability results rule out deterministic dependence, and gives conditions under which identifiability still holds in linear SCMs.

## 4. Validating on synthetic data with known ground truth first
- **Runge et al. (2019)** *Nat. Commun.*, DOI 10.1038/s41467-019-10105-3. **FT**. Ground truth is scarce in Earth science, so the paper recommends synthetic model systems that mimic the challenges of geoscience data. It launched the causeme.net benchmark platform.
- **Tibau X-A, Reimers C, Gerhardus A, Denzler J, Eyring V, Runge J (2022).** A spatiotemporal stochastic climate model for benchmarking causal discovery methods for teleconnections. *Environmental Data Science* 1. DOI 10.1017/eds.2022.11. Journal. **FT**. Builds a gridded SAVAR model with known causal links and uses it to show the strengths and weaknesses of grid-level and mode-level methods.

## 5. Hidden confounders
- **Gerhardus A, Runge J (2020).** High-recall causal discovery for autocorrelated time series with latent confounders (LPCMCI). arXiv:2007.01884, DOI 10.48550/arXiv.2007.01884. **Preprint** (no journal DOI found; a 2021 EGU abstract exists at 10.5194/egusphere-egu21-8259). **FT-pre**. FCI-type methods have low recall on autocorrelated data. LPCMCI tolerates latent confounders but still assumes faithfulness and no selection variables.
- **Gerhardus A (2024).** Characterization of causal ancestral graphs for time series with latent confounders. *Annals of Statistics*. DOI 10.1214/23-aos2325. Journal. **META**. Theory behind the graph objects LPCMCI outputs. Not read.

## 6. Regime-dependent causal relationships
- **Saggioro E, de Wiljes J, Kretschmer M, Runge J (2020).** Reconstructing regime-dependent causal relationships from observational time series. *Chaos* 30. DOI 10.1063/5.0020538 (arXiv 2007.00267). Journal. **FT-pre**. Regime-PCMCI assumes a persistent, discrete regime variable, with stationary links inside each regime. It can detect links that change direction, lag or sign between regimes. One pooled graph across TC life-cycle stages may hide these changes.

## 7. Model intervention / mechanism-denial vs statistical association
- **Kretschmer M, Adams SV, Arribas A, Prudden R, Robinson N, Saggioro E, Shepherd TG (2021).** Quantifying causal pathways of teleconnections. *BAMS* 102, E2247–E2263. DOI 10.1175/bams-d-20-0117.1. Journal. **FT** (Reading repository copy, not the AMS PDF). The causal analysis has to state expert knowledge explicitly. It is "not meant to compete with traditional climate model experiments"; comparing observational causal estimates with model interventions works as cross-validation.
- **Blackport R, Screen JA (2021).** Observed statistical connections overestimate the causal effects of Arctic sea ice changes on midlatitude winter climate. *J. Climate* 34, 3021–3038. DOI 10.1175/jcli-d-20-0293.1. Journal. **ABS**. AMIP experiments with prescribed sea ice show much weaker effects than the observed statistics suggest. The statistics are inflated because circulation also drives sea ice, a reverse/common-driver effect.

## 8. Empirical laws failing outside their calibration regime (drag coefficient)
- **Powell MD, Vickery PJ, Reinhold TA (2003).** Reduced drag coefficient for high wind speeds in tropical cyclones. *Nature* 422, 279–283. DOI 10.1038/nature01481. Journal. **META** (no abstract or PDF available). Record and title confirmed. I did not verify any content beyond the title.
- **Donelan MA, Haus BK, Reul N, Plant WJ, et al. (2004).** On the limiting aerodynamic roughness of the ocean in very strong winds. *GRL* 31. DOI 10.1029/2004gl019460. Journal. **ABS**. The drag coefficient is reliably measured only below about 20 m/s. The abstract asks whether that trend can simply be extrapolated to hurricane winds, which is the caution needed here.
- Related, on the bench's own reference law: **Gee K, Ravela S (2026).** Learning a stochastic differential equation model of tropical cyclone intensification from reanalysis. arXiv:2601.08116, DOI 10.48550/arXiv.2601.08116. **Preprint**, **FT-pre**. The model is trained on ERA5 and IBTrACS for 2016–2020 only. The authors say the noise calibration is untested above about 42 m/s and probably causes LMI to be overestimated. (Check that this is the "Gee & Ravela equation" you mean.)

## 9. How well reanalyses represent TCs
- **Hodges K, Cobb A, Vidale PL (2017).** How well are tropical cyclones represented in reanalysis datasets? *J. Climate* 30, 5243–5264. DOI 10.1175/jcli-d-16-0557.1. Journal. **FT** (Reading repository copy). Almost every IBTrACS storm can be found in reanalyses, but intensity (10 m wind and MSLP) is significantly underestimated. Higher resolution does not reliably give more intense storms. This paper predates ERA5.
- **Slocum CJ, Razin MN, Knaff JA, Stow JP (2022).** Does ERA5 mark a new era for resolving the tropical cyclone environment? *J. Climate* 35, 7147–7164. DOI 10.1175/jcli-d-22-0127.1. Journal. **ABS** (NOAA copy returned 403). Says reanalyses usually resolve TCs and their environment poorly, and compares ERA5 environmental diagnostics with SHIPS.

## 10. Pre-registration
- **Nosek BA, Ebersole CR, DeHaven AC, Mellor DT (2018).** The preregistration revolution. *PNAS* 115, 2600–2606. DOI 10.1073/pnas.1708274114. Journal. **FT-pre** (OSF preprint copy). Mistaking postdiction for prediction lowers credibility. Fixing predictions in advance keeps the two apart.
- **Ledgerwood A (2018).** The preregistration revolution needs to distinguish between predictions and analyses. *PNAS*. DOI 10.1073/pnas.1812592115. **META**. A commentary: pre-registered analysis plans are not the same as pre-registered predictions. I found no geoscience-specific preregistration paper.

## 11. Causal discovery applied to TC intensification
- **Ganesh S S, Beucler T, Tam FI-H, Gomez MS, Runge J, Gerhardus A (2023).** Selecting robust features for machine-learning applications using multidata causal discovery. *Environmental Data Science* 2. DOI 10.1017/eds.2023.21. Journal. **FT**. Applies PC1/PCMCI across many TCs to choose intensity predictors. It assumes causal sufficiency and causal stationarity, and the authors say sufficiency "is not necessarily fulfilled" in this setting.
- **Ganesh S S, Tam FI-H, Gomez MS, McGraw M, DeMaria M, Musgrave K, Runge J, Beucler T (2026).** Multidata causal discovery for statistical hurricane intensity forecasting. *Weather and Forecasting* 41, 1359–1375. DOI 10.1175/waf-d-25-0208.1 (arXiv 2510.02050). Journal. **FT-pre**. Uses ERA5-replicated SHIPS predictors. Storms are aligned at minimum central pressure so causal stationarity holds across storms. Validation is forecast skill against IBTrACS, not a known causal truth.

## 12. Spatial fields, dimension reduction and scale
- **Runge J, Petoukhov V, Donges JF, Hlinka J, et al. (2015).** Identifying causal gateways and mediators in complex spatio-temporal systems. *Nature Communications* 6. DOI 10.1038/ncomms9502. Journal. **ABS**. Uses dimension reduction, then causal reconstruction, then causal-effect network measures to separate direct from indirect pathways in atmospheric fields.
- **Nowack P, Runge J, Eyring V, Haigh JD (2020).** Causal networks for climate model evaluation and constrained projections. *Nature Communications* 11. DOI 10.1038/s41467-020-15195-y. Journal. **FT**. Applies PCA-Varimax to SLP anomalies to get components, then runs PCMCI on them. This is the standard reduce-then-PCMCI pipeline.
- **Tibau et al. (2022)**, DOI 10.1017/eds.2022.11. **FT**. Benchmarks grid-level against mode-level (PCA-Varimax) discovery on known ground truth, and introduces a grid-level method (Mapped-PCMCI).

---
**Sources searched:** Crossref (ISSN filters: Nat. Commun. 2041-1723, Sci. Adv. 2375-2548, J. Climate 0894-8755, BAMS 0003-0007, Nature 0028-0836, Chaos 1054-1500, PNAS 0027-8424, GRL 0094-8276, plus unfiltered title searches); OpenAlex (topic searches over MWR/WAF/JAS/J. Climate/BAMS, and location look-ups for repository PDFs); arXiv (TC + causal discovery, PCMCI, determinism, faithfulness, latent confounders, Gee/Ravela). Not searched: SIAM journals, PNAS Nexus, QJRMS, JGR, J. Mach. Learn. Res./PMLR proceedings, and grey literature beyond EGU abstracts that came up in results.

**Needs your attention:** these are abstract-only or metadata-only. Please download them through your university library and attach them with `@file`. I will then read them and update the assessment.
- Powell et al. 2003, 10.1038/nature01481 (metadata only. Highest priority, because no content from it is verified)
- Donelan et al. 2004, 10.1029/2004gl019460
- McGraw & Barnes 2018, 10.1175/jcli-d-17-0334.1
- Ebert-Uphoff & Deng 2012, 10.1175/jcli-d-11-00387.1
- Blackport & Screen 2021, 10.1175/jcli-d-20-0293.1
- Slocum et al. 2022, 10.1175/jcli-d-22-0127.1
- Runge et al. 2015, 10.1038/ncomms9502
- Gerhardus 2024, 10.1214/23-aos2325 (metadata only)
- Ledgerwood 2018, 10.1073/pnas.1812592115 (metadata only)
- Runge et al. 2023 "Causal inference for time series", *Nat. Rev. Earth Environ.*, 10.1038/s43017-023-00431-y (metadata only. A likely up-to-date review that I did not cite above)

**Unverified:** none of the references cited lack a DOI. Caveats:
- LPCMCI (UAI 2020) and Yang et al. (CLeaR 2022) appeared in proceedings, but I found no journal DOI, so they are cited by arXiv DOI.
- I could not find a paper giving an "accepted empirical Gee & Ravela intensity equation" other than arXiv:2601.08116, which is a learned SDE.
- I found no paper on preregistration in geoscience.
