# Week 3 plan (A2: conformal prediction intervals for PM2.5)

## Hypotheses
- H1: Split conformal intervals under-cover in winter episodes (empirical coverage below the nominal 90%), because calibration residuals come from calmer periods.
- H2: Rolling-window and adaptive (ACI) calibration restore coverage close to 90% in episodes, at the cost of wider intervals.
- H3 (novelty): Episode-aware calibration (calibrating on past high-PM2.5 episodes) gives narrower intervals than rolling calibration at similar coverage.

## Setup
- Base model: LightGBM + rolling features (best 24 h RMSE in week 2); horizons 1 / 6 / 24 h.
- Split: train 2019-10 to 2021-03, calibration 2021-04 to 2022-03, test 2022-04 to 2025-03 [to confirm with mentor].
- Nominal coverage: 90%.
- Winter episode (provisional): at least 24 consecutive hours with PM2.5 above 35 ug/m3 in Nov-Feb [to confirm].

## Experiments (ablation)
- Methods: split, rolling window, ACI, episode-aware.
- Factors: calibration window length (30 / 90 / 180 days), horizon; ERA5 features on/off if the data is available.
- Seeds: 5 (0-4) for LightGBM training.

## Metrics
Coverage (overall, by season, by episode), interval width, Winkler score.

## Schedule
Mon plan; Tue run experiments; Wed statistical tests + peer review; Thu final figures + Methods draft; Fri peer-review checklist + Weekly Report 3 + tag A2-w3.

## Open questions for the mentor
Split approval; winter-episode definition; ERA5 variables; shared track protocol and benchmark split.
