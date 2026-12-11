# A2: Conformal prediction intervals for PM2.5 forecasts

**Intern:** Marlen Raimbekov (I02) · **Mentor:** Tauheed Khan · **Track:** Air-quality & time-series forecasting · **Version:** v1, 11 Dec 2026

## 1. Research question
Can split, rolling and adaptive conformal prediction give calibrated coverage for PM2.5 forecasts in Bishkek under the winter-episode regime shift?

## 2. Motivation
Point forecasts of PM2.5 are poor exactly when it matters: in winter episodes the hourly series jumps by an order of magnitude (max 855 µg/m³, top-10 hourly values all in Dec-Feb). Standard conformal prediction assumes exchangeability, which time series violate (lag-1 autocorrelation 0.87, lag-24 0.57). We test whether calibrated intervals survive this shift.

## 3. Data
- US Embassy Bishkek PM2.5 (OpenAQ, location 8827, sensor 25744): hourly, 2019-10-28 to 2025-03-04, 38,281 rows, ~20.7% of hours missing.
- ERA5 meteorology (variables [to confirm with mentor]).
- Licence: US Public Domain. Data card: `docs/data_card.md`.

## 4. Method
1. **Baselines (week 1):** persistence, seasonal-naive (24 h), AR(24) ridge on a walk-forward split; horizons 1/6/24 h.
2. **Point models (week 2):** LightGBM and GRU; MAE/RMSE per horizon.
3. **Conformal wrappers (week 3):** split, rolling and adaptive conformal (ACI); coverage by season and by winter episode.
4. **Write-up (week 4):** results table, calibration figure, ~1,500-word section, poster.

**Split (chronological, [to confirm]):** train 2019-10 to 2021-03, calibration 2021-04 to 2022-03, test 2022-04 to 2025-03.

## 5. Metrics
Empirical coverage (target 90%), mean interval width, Winkler score; MAE/RMSE for point forecasts.

## 6. Week-1 result
Walk-forward baseline on the test period (from 2022-04-01), RMSE at 1/6/24 h:
persistence 25.0/41.9/44.2; seasonal-naive 44.4/44.3/44.2; AR24 ridge 23.6/34.8/39.1.
AR24 is best on RMSE at all horizons. Files: `notebooks/01_baseline.ipynb`, `results/baseline.csv`.

## 7. Deliverables and timeline
| Week | Deliverable |
|---|---|
| 1 (to 11 Dec) | repo + environment, baseline, this proposal |
| 2 (to 18 Dec) | LightGBM/GRU results (`results/results_v1.csv`), lightning slides |
| 3 (to 25 Dec) | conformal intervals, multi-seed runs, figures |
| 4 (to 1 Jan) | `docs/section.md`, poster |

Extension (if time allows): quantile-regression and Bayesian baselines, episode-aware calibration.

## 8. Risks and open questions
- Gaps (~20% missing, longest 744 h): handling to be agreed with mentor.
- Definition of a "winter episode" (e.g. daily mean > 35 µg/m³) [to confirm].
- The feed stops in March 2025, so the test period is fixed.
- Winter 2022/23 has only 93 of 120 days.
