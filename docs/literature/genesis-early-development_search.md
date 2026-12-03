# Literature search: genesis-early-development

I found the official definitions you asked for, but the literature gives fewer independent sources than you wanted for one of the two genesis definitions. Defining genesis as **first reaching tropical-storm strength (34–35 kt, or 17 m s⁻¹)** has 3 independent sources I read in full. Defining it as **first best-track record as a tropical depression** has only 1 independent peer-reviewed source plus 1 preprint. **No paper I found defines an "early-development period" from genesis to tropical-storm strength.** Most PDFs from AMS journals (BAMS, MWR, WAF, JAS) were blocked, so the main pre-genesis studies there are abstract-only.

## 1. Official definitions (pages fetched with curl; quotes are verbatim)

**NHC glossary, https://www.nhc.noaa.gov/aboutgloss.shtml**
- **Tropical Depression:** "A tropical cyclone in which the maximum sustained surface wind speed (using the U.S. 1-minute average) is 33 kt (38 mph or 62 km/hr) or less."
- **Tropical Storm:** "…ranges from 34 kt (39 mph or 63 km/hr) to 63 kt (73 mph or 118 km/hr)."
- **Tropical Cyclone:** "A warm-core non-frontal synoptic-scale cyclone, originating over tropical or subtropical waters, with organized deep convection and a closed surface wind circulation about a well-defined center."
- **Tropical Disturbance:** "A discrete tropical weather system of apparently organized convection -- generally 100 to 300 nmi in diameter -- … maintaining its identity for 24 hours or more."
- **Tropical Wave:** "A trough or cyclonic curvature maximum in the trade-wind easterlies."
- **Potential Tropical Cyclone:** "a disturbance that is not yet a tropical cyclone, but which poses the threat of bringing tropical storm or hurricane conditions to land areas within 72 hours."
- **Invest:** "A weather system for which a tropical cyclone forecast center (NHC, CPHC, or JTWC) is interested in collecting specialized data sets … The designation of a system as an invest does not correspond to any particular likelihood of development."
- **"Tropical cyclogenesis":** there is no NHC glossary entry. The NWS glossary (https://forecast.weather.gov/glossary.php?word=cyclogenesis) gives only the generic "Cyclogenesis … The formation or intensification of a cyclone or low-pressure storm system."

**When a storm is named.** No fetched page says "named at 34 kt" in one sentence. Two pages together imply it:
- NOAA Ocean Service (https://oceanservice.noaa.gov/facts/cyclone.html): "If a depression intensifies such that its maximum sustained winds reach 39 miles per hour, the tropical cyclone becomes a tropical storm."
- NHC names page (https://www.nhc.noaa.gov/aboutnames.shtml): "Atlantic tropical storms had been named from lists…"
- The HURDAT2 format document adds that non-developing tropical depressions "were given names (actually numbers, such as 'TEN')".

## 2. How studies define genesis time

| # | Source | DOI / URL | Basis | Definition |
|---|---|---|---|---|
| A | NHC, HURDAT2 format doc (Atlantic) | https://www.nhc.noaa.gov/data/hurdat/hurdat2-format-atl-1851-2021.pdf | Read | Storms are ordered by "the date/time of the first tropical or subtropical cyclone record". The LO status is "typically assigned at the beginning of a system's lifecycle". |
| B | Dunkerton, Montgomery & Wang 2009, *ACP* | 10.5194/acp-9-5587-2009 | Full text read | Uses "best-track genesis time", meaning when "a tropical depression is born" (implicit, not stated as a formal definition). |
| C | Kieu et al. 2025, arXiv (preprint) | 10.48550/arXiv.2512.17711 | Full text read (preprint) | "we first define a TCG reference as the first time a storm is classified as a TD". |
| D | Le et al. 2026, *Geosci. Model Dev.* (same group as C) | 10.5194/gmd-19-4009-2026 | Full text read | "define a positive TCG event as the first time a storm was recorded in the best track data". |
| E | Tory et al. 2013, *ACP* | 10.5194/acp-13-2115-2013 | Full text read | TC declaration uses "a universal TC definition of 17 m s⁻¹ sustained (10 min mean) wind" (IBTrACS). |
| F | Gjorgjievska & Raymond 2014, *ACP* | 10.5194/acp-14-3065-2014 | Full text read | "cyclogenesis to refer to the intensification of a precursor disturbance into a tropical storm (TS)". |
| G | Gao et al. 2025, *Nat. Commun.* | 10.1038/s41467-025-56433-5 | Full text read (arXiv copy of the published article) | "Thirty-five knots are typically used as the threshold for TC genesis"; the pre-genesis stage starts at the first 30 kt record. |
| H | Schreck et al. 2026, arXiv (preprint) | 10.48550/arXiv.2606.30920 | Full text read (preprint) | Refers to "the conventional NHC tropical storm genesis designation (∼34 kt…)". |

**Tally (independent = different group and different data or method):**
- **Genesis = first tropical-storm-strength record (34–35 kt or 17 m s⁻¹):** 3 peer-reviewed (E, F, G) plus 1 preprint (H). This meets your threshold of 3.
- **Genesis = first tropical-depression record:** 1 peer-reviewed (B, implicit) plus 1 preprint (C), plus the NHC document (A). This is below your threshold.
- **Genesis = first best-track record of any status:** 1 source (D).
- **Early development = genesis until tropical-storm strength, or a fixed number of hours:** 0 sources found.

The nearest evidence for the early-development length is my own count, not from any paper. I computed it from the HURDAT2 data file for 1991–2025 storms: median 18 h from first record to first tropical-storm or subtropical-storm record (n = 518), 90th percentile ≈ 55 h.

## 3. How far back precursor windows go before genesis

| Source | Basis | Window |
|---|---|---|
| B: Dunkerton et al. 2009 | Full text | Wave speed was fitted "3 days prior to genesis, or (2 days prior) + (1 day after)". For Debby (2000) the surface circulation closes "48 h prior to best-track genesis" and the lower-tropospheric gyre goes back 54 h. Best-track genesis "can be earlier than the initial (real-time) estimate by as much as 2 days". |
| E: Tory et al. 2013 | Full text | "90 % show enhanced OWZ for at least 24 h prior to declaration". OWZ is the low-level rotation measure that paper introduces; thresholds were set from the "48 h prior to TC declaration". |
| G: Gao et al. 2025 | Full text | Undisturbed ocean baseline taken on "Days −10 to −4" before the pre-genesis day. |
| C: Kieu et al. 2025 (preprint) | Full text | Input windows of 6–48 h tested; ">36 hours prior does not improve" detection. |
| Matsuoka et al. 2018, *PEPS* (western North Pacific, model simulation), 10.1186/s40645-018-0245-y | Abstract only | Detects "91.2%, 77.8%, and 74.8% of precursors 2, 5, and 7 days before their formation". |
| Zawislak & Zipser 2014, *MWR*, 10.1175/mwr-d-14-00028.1 | Abstract only | Pre-genesis convection compared "within the day prior to formation". |
| Kieu & Nguyen 2024, *Sci. Data*, 10.1038/s41597-024-03281-5 | Abstract only | Formation dataset built for "lead times (0-72 hours)". |
| Hopsch, Thorncroft & Tyle 2010, *MWR*, 10.1175/2009mwr2760.1 | Abstract only | Developing African easterly waves are distinct "two days before reaching the West African coast". This is relative to the coast, not to genesis. |
| Montgomery et al. 2012 (PREDICT), *BAMS*, 10.1175/bams-d-11-00046.1 | Abstract only | Wave-relative sampling of pre-depression disturbances; the abstract gives no window. |

**Tally of independent sources per window:**
- **≥24 h:** E, plus Zawislak & Zipser (abstract).
- **48 h:** B and E (both full text), plus Matsuoka (abstract). 2 read in full.
- **72 h / 3 days:** B (full text), plus Kieu & Nguyen dataset (abstract) and the NHC 72-h potential-tropical-cyclone horizon.
- **5–7 days:** Matsuoka only (abstract), so not corroborated.
- **4–10 days:** G only (ocean baseline).

The stated reasons for these windows are when the wave-relative closed circulation forms (B), the uncertainty in genesis timing (B, C, E), and longer windows diluting the signal (C).

## 4. Is the first HURDAT2/IBTrACS point already at tropical-depression stage?

Not always. My count of first-record status for 1991–2025 HURDAT2 storms (576) is:
- **TD:** 324
- **LO / DB / WV (pre-TC low, disturbance, tropical wave):** 156, about 27%
- **TS:** 40
- **EX:** 36
- **SD / SS:** 20

In total, 500 of 576 storms start below 34 kt. The format document's genesis identifier "G" appears on only 1 storm, so don't rely on it. Dunkerton et al. (B) note that the closed circulation predates best-track genesis "by a day or more".

**For your study:** I'd start the window at least 72 h, preferably 5 days, before the first tropical-depression or tropical-cyclone record. The 72 h is supported by B plus abstract-level sources; 5 days rests on one abstract only. Label pre-TC records (LO/DB/WV) as pre-genesis. Treat early development as running from the first tropical-depression record to the first 34 kt record, and say that this is your own operational choice, since no paper defines it.

**Sources searched:** Crossref (BAMS, MWR, WAF, JAS, GRL ISSN filters, plus unfiltered title searches); OpenAlex (ACP, QJRMS, GRL, JGR, JAMES, TCRR, Nature-family and other filters); arXiv; NHC glossary, names, climatology and HURDAT2 pages and data file; NWS glossary; NOAA Ocean Service; WMO naming page. I did not search Journal of Climate or the SIAM journals. These pages or files were blocked or unavailable: the NOAA JetStream pages (403), the AOML FAQ, and the AMS, Wiley and Springer PDFs.

**Needs your attention** (abstract-only; download through your library and attach with `@file`, then I'll read them and update this):
- 10.1175/bams-d-11-00046.1 (Montgomery et al. 2012, PREDICT)
- 10.1175/2009mwr2760.1 (Hopsch et al. 2010)
- 10.1175/2011mwr3617.1 (Peng et al. 2012)
- 10.1175/mwr-d-14-00028.1 and 10.1175/mwr-d-13-00253.1 (Zawislak & Zipser 2014)
- 10.1175/2009jas3420.1 (Wang et al. 2010, Felix)
- 10.1175/2008mwr2545.1 (Kerns & Zipser 2009)
- 10.1175/mwr-d-15-0106.1 (Brammer & Thorncroft 2015)
- 10.1175/waf-d-12-00073.1 (Cossuth et al. 2013)
- 10.1186/s40645-018-0245-y (Matsuoka et al. 2018)
- 10.1038/s41597-024-03281-5 (Kieu & Nguyen 2024)
- 10.1175/2009bams2755.1 (Knapp et al. 2010, IBTrACS)
- 10.1175/mwr-d-12-00254.1 (Landsea & Franklin 2013)

**Unverified:** "Wang et al. 2012", which you named, could not be identified, so it is not cited. Two sources are preprints with no published version found (10.48550/arXiv.2512.17711 and 10.48550/arXiv.2606.30920).
