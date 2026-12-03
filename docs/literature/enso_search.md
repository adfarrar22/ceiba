# ENSO as regime vs control vs node: literature check

Basis labels: **FT** = full text read (PDF downloaded and checked), **PFT** = preprint full text read (the published version may differ), **ABS** = abstract only.

## 1. ENSO effect on the TC environment (Atlantic La Niña / Pacific El Niño)
- **Camargo, Emanuel & Sobel 2007**, "Use of a Genesis Potential Index to Diagnose ENSO Effects on Tropical Cyclone Genesis", *J. Climate*. DOI 10.1175/JCLI4282.1. Journal. **FT** (author copy, ldeo.columbia.edu). Supports both the asymmetry and the mechanism. From the abstract: "in El Niño years, relative humidity and vertical shear are important for the reduction in genesis seen in the Atlantic basin". The ASO composites show "the well-known decrease of cyclone activity in the North Atlantic … and an increase in the eastern and central Pacific". Caveat: ENSO years here are the top and bottom 25% of ASO Niño‑3.4 values, not ONI.
- **Gray 1984**, "Atlantic Seasonal Hurricane Frequency. Part I: El Niño and 30 mb QBO Influences", *MWR*. DOI 10.1175/1520-0493(1984)112<1649:ASHFPI>2.0.CO;2. Journal. **FT** of the CSU 1983 technical-report version (mountainscholar.org); the MWR version may differ. Supports: El Niño raises upper-tropospheric westerlies over the Caribbean, and "Such anomalous westerly winds inhibit tropical cyclone activity by developing more tropospheric vertical wind shear".
- **Klotzbach 2011**, "The Influence of ENSO and the AMO on Caribbean Tropical Cyclone Activity", *J. Climate*. DOI 10.1175/2010JCLI3705.1. **ABS**. Supports that ENSO changes Caribbean activity through vertical shear and column stability, with much more activity under La Niña.
- Also verified, but **ABS** only:
  - Tang & Neelin 2004, *GRL*, 10.1029/2004GL021072: tropospheric warming / stability pathway.
  - Goldenberg & Shapiro 1996, *J. Climate*, 10.1175/1520-0442(1996)009<1169:PMFTAO>2.0.CO;2: shear is the key factor.
  - Camargo & Sobel 2005, *J. Climate*, 10.1175/JCLI3457.1: more intense, longer-lived WNP TCs in El Niño years.

## 2. Common driver vs effect modifier; does splitting by regime remove confounding?
- **Saggioro, de Wiljes, Kretschmer & Runge 2020**, "Reconstructing regime-dependent causal relationships from observational time series", *Chaos* 30, 113115. DOI 10.1063/5.0020538. arXiv:2007.00267. **PFT**.
  - Verbatim: "While known changes in the background signal can be accounted for by restricting the time series to the stationary regimes, PCMCI cannot handle unknown background regimes which constitute a particular case of latent confounding."
  - Verbatim: "we assume a persistent and discrete regime variable leading to a finite number of regimes within which we may assume stationary causal relations."
  - Verbatim: "a causal interpretation of estimated links … still assumes causal sufficiency, that is, no unobserved common causes."
  - Supports: splitting by a known, persistent, discrete regime is a legitimate design. Within a regime, causal sufficiency is still assumed. The paper does not discuss residual confounding from variation of the regime variable inside a regime.
- **Kretschmer, Adams, Arribas, Prudden, Robinson, Saggioro & Shepherd 2021**, "Quantifying Causal Pathways of Teleconnections", *BAMS* 102(12). DOI 10.1175/BAMS-D-20-0117.1. **FT** (CentAUR repository copy of the published PDF).
  - Verbatim: "If one is for instance interested in the causal effect of X on Y, only those processes that could confound the analysis, i.e., common drivers of X and Y, have to be included."
  - Verbatim: "While it is necessary to block the effect of a common driver, it can lead to a bias if done for a common effect or an indirect pathway."
  - Verbatim, on regime stratification: "we first stratify ENSO into terciles describing La Niña, neutral, and El Niño states… Since we consider ENSO as a common driver of IOD and AU, we need to control for it… We do this by conditioning the IOD–AU association on the phase of ENSO."
  - Supports: conditioning on the categorical ENSO phase is used as the adjustment for ENSO as a common driver. This is a direct precedent for treating the regime split as a control. The paper does not quantify confounding left over from within-tercile ENSO amplitude.
- **Runge et al. 2019**, "Inferring causation from time series in Earth system sciences", *Nat. Commun.* 10, 2553. DOI 10.1038/s41467-019-10105-3. **FT** (Europe PMC full-text XML, PMC6572812).
  - Lists "nonlinearity (3), also in the form of state-dependence and synergistic behavior (4)" and "signals from different processes acting on vastly different time scales (5)" as challenges.
  - Notes categorical regime indices "require methods that deal with discrete, and also mixed data types".
  - Supports: state dependence (effect modification) and the common-driver problem are distinct challenges.
- **Residual confounding from categorising a continuous confounder** (epidemiology, **ABS** only):
  - Becher 1992, *Stat. Med.*, 10.1002/sim.4780111308: the concept "quantifies the effects of categorizing continuous covariables".
  - Brenner (first author) 1997, *Epidemiology*, 10.1097/00001648-199707000-00014: residual confounding from mis-specified control of continuous confounders.
  - No climate or causal-discovery paper found that states this explicitly.

## 3. Time-scale mismatch (slow driver as background regime vs node)
- **Saggioro et al. 2020** (above; **PFT**). The season "defines the background-regime and operates on a longer time scale (several months) than the causal relations among ENSO and Indian rainfall (several weeks)." Also: "regimes have strong persistence… operate and affect causal relations on much longer time scales than the causal relations among the individual processes." Supports treating a slow mode as a regime over a faster network. Note that the regime in their example is the season, and ENSO is a node.
- **Di Capua et al. 2020**, "Tropical and mid-latitude teleconnections interacting with the Indian summer monsoon rainfall: a theory-guided causal effect network approach", *Earth Syst. Dynam.* 11, 17–34. DOI 10.5194/esd-11-17-2020. **FT**. For a weekly causal network they removed interannual variability, which includes ENSO, rather than including it: "Since the interannual variability may affect the analysis, we … filter the data by removing from each JJAS season its seasonal average." This is a third option besides regime or node: filter the slow mode out.
- **Kretschmer, Coumou, Donges & Runge 2016**, "Using Causal Effect Networks to Analyze Different Arctic Drivers of Midlatitude Winter Circulation", *J. Climate*. DOI 10.1175/JCLI-D-15-0654.1. **FT** of the accepted manuscript (CentAUR). Uses "monthly means… as we are testing mechanisms which are expected to act on monthly time scales", with half- and quarter-monthly sensitivity tests. Flags ENSO as a possible omitted common driver: "tropical teleconnections like ENSO could influence both the Arctic Stratosphere and sea level pressure in Central Asia". Supports that the time resolution must match the process, and that an excluded slow driver can produce spurious links.

## 4. ENSO indices and classification sensitivity
- **van Oldenborgh et al. 2021**, "Defining El Niño indices in a warming climate", *Environ. Res. Lett.* 16, 044003. DOI 10.1088/1748-9326/abe9ed. **FT**.
  - The ONI "is a 3 month averaged Niño3.4 index" whose baseline NOAA shifts every five years.
  - The NOAA CPC ONI has run "up to about 0.4 °C" warmer than a relative ONI, "comparable with the thresholds used to define El Niño and La Niña, 0.5 °C averaged over three months".
  - Supports: the choice of index changes which months fall into each phase under warming.
- **Wolter & Timlin 2011**, "El Niño/Southern Oscillation behaviour since 1871 as diagnosed in an extended multivariate ENSO index (MEI.ext)", *Int. J. Climatol.* DOI 10.1002/joc.2336. **ABS** (Wiley returned 403). Supports that the MEI is a multivariable index distinct from Niño‑3.4 or the SOI. This is MEI.ext, not the MEI.v2 paper; MEI.v2 was not verified.
- **Kim, Webster & Curry 2009**, "Impact of Shifting Patterns of Pacific Ocean Warming on North Atlantic Tropical Cyclones", *Science* 325. DOI 10.1126/science.1174062. **ABS**. Central-Pacific warming is associated with more Atlantic TCs, opposite to Eastern-Pacific warming, through main-development-region shear. This implies "El Niño" is not a single regime for the Atlantic.

## 5. Causal discovery (PCMCI-type) applied to Atlantic TC variables
- **Ganesh S. et al. 2025**, "Multidata Causal Discovery for Statistical Hurricane Intensity Forecasting". arXiv:2510.02050, DOI 10.48550/arXiv.2510.02050. Preprint. **PFT**. Multidata PC on ERA5/SHIPS for 247 Atlantic TCs (2000–2021), which "assum[es] that their intensity evolution shares a common causal structure that can be represented by a single causal graph". ENSO does not appear in the extracted text: it is used neither as a regime nor as a conditioning variable.
- **Ganesh S. et al. 2023**, "Selecting robust features for machine-learning applications using multidata causal discovery", *Environmental Data Science*. DOI 10.1017/eds.2023.21 (arXiv:2304.05294). **PFT**. The methods precedent (PC1/PCMCI multidata in Tigramite). No ENSO conditioning found.
- **No paper found** that uses ENSO as a regime or conditioning variable in a causal-discovery analysis of TC variables.

---
**Sources searched:**
- Crossref, restricted to MWR, J. Climate, BAMS, GRL and Science.
- OpenAlex for topics, OA journal sets (GRL, Nat Commun, Sci Adv, npj CAS, WCD, ERL, Clim Dyn) and repository locations.
- arXiv for TC causal discovery and Saggioro.
- Europe PMC for the Runge 2019 full text.
- Not searched: SIAM, PNAS Nexus, Nature, WAF.
- Not found: an open-access copy of Kim 2009 or Tang & Neelin 2004.
- Runge 2018 (*Chaos*, 10.1063/1.5025050): DOI confirmed, but the AIP PDF was blocked and no arXiv copy was found. Abstract only, not relied on.

**Needs your attention (abstract only; download through your library and attach with @file):**
- Klotzbach 2011, 10.1175/2010JCLI3705.1
- Tang & Neelin 2004, 10.1029/2004GL021072
- Goldenberg & Shapiro 1996, 10.1175/1520-0442(1996)009<1169:PMFTAO>2.0.CO;2
- Camargo & Sobel 2005, 10.1175/JCLI3457.1
- Kim, Webster & Curry 2009, 10.1126/science.1174062
- Wolter & Timlin 2011, 10.1002/joc.2336
- Becher 1992, 10.1002/sim.4780111308
- Brenner (first author) 1997, 10.1097/00001648-199707000-00014
- Runge 2018, 10.1063/1.5025050

**Unverified:**
- MEI.v2 paper: not searched; a DOI is needed.
- The ONI "5 consecutive overlapping seasons" rule: not found in any document read here, since it is a NOAA CPC web definition. Cite the CPC page directly.
- No verified source states that within-phase ENSO amplitude leaves residual confounding in climate causal discovery. Treat that as your own argument, supported only by the epidemiology abstracts above.
