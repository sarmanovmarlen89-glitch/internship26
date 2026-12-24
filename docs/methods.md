# Methods (draft v1) — A2: Conformal prediction intervals for PM2.5 forecasts

Status: draft of 24 Dec 2026. Items marked **[TO CONFIRM]** depend on the mentor's answer.

## 1. Data

Hourly PM2.5 (ug/m3) from the US Embassy monitor in Bishkek, 28 Oct 2019 19:00 UTC to 4 Mar 2025 11:00 UTC (46,889 hourly slots on a regular grid). Missing hours are kept as missing and are not imputed; the longest gap is 744 h (Feb 2023). ERA5 meteorology is planned for the extension phase and is not used in the results below.

## 2. Point forecasts

We forecast PM2.5 at horizons h = 1, 6 and 24 h with a separate LightGBM regressor per horizon (direct strategy). Features at forecast origin t: the last 24 hourly values (lag0..lag23), hour of day, day of week, month, and rolling mean and maximum over 24 h and 168 h. Hyperparameters (fixed): 300 trees, learning rate 0.05, 31 leaves, subsample 0.8, column sample 0.8. Predictions are clipped at 0. Five seeds (0-4) are run; the seed only changes LightGBM's subsampling.

**Walk-forward protocol.** From April 2021 to March 2025 the model is refitted at the start of each month m0 on origins t with t < m0 - h (the target of the last training origin is therefore known before m0) and used to forecast all origins in month m0. This gives one out-of-sample (OOS) forecast per origin.

**Two training modes.** The baseline table (`results/results_v1.csv`) trains and tests on complete-case rows only (all 24 lags present). The conformal experiments use all rows with a target and lag0 available, because the OOS stream must be defined for as many origins as possible. At h = 6 this lowers RMSE from 36.2 to about 33 ug/m3; both numbers are reported and must not be mixed.

## 3. Chronological split

Train: 2019-10 to 2021-03. Calibration: 2021-04 to 2022-03. Test: origins from 2022-04-01 (19,352 test origins at h = 24 and 3 years of data). **[TO CONFIRM with mentor]** (split dates and shared track protocol).

## 4. Conformal methods

Nonconformity score: absolute residual |y - y_hat|. Nominal coverage 90% (alpha = 0.10). Interval = [max(y_hat - q, 0), y_hat + q].

- **Split conformal.** q is the ceil((n+1)(1-alpha))/n empirical quantile of calibration residuals; only origins with t + h < 2022-04-01 are used, so no calibration target lies in the test period. q is fixed for the whole test period.
- **Rolling conformal.** q is the quantile of residuals in a trailing window of W = 30, 90 or 180 days. A residual for origin t' is only known at t' + h, so at origin t only origins t' <= t - h are used. At least 200 residuals are required; otherwise no interval is issued (these rows are excluded from all metrics of that method).
- **Adaptive conformal inference (ACI)**, Gibbs and Candes (2021). The working level alpha_t is updated as alpha_{t+1} = alpha_t + gamma (alpha - err_t), using only outcomes already known at t (delay h). q is the (1 - alpha_t) quantile of the last 90 days of known residuals (the window maximum if alpha_t <= 0, and 0 if alpha_t >= 1). gamma = 0.005 and 0.02.

## 5. Evaluation

Groups are defined by the target time t + h: all test, winter (Nov-Feb), summer, **winter episode**, and winter without episode. **Provisional episode definition:** at least 24 consecutive hours with PM2.5 > 35 ug/m3 in Nov-Feb (2,075 hours in the full series). **[TO CONFIRM with mentor]**.

Metrics: empirical coverage, mean interval width, and the Winkler score W = width + (2/alpha) * (distance by which y lies outside the interval). Results are the mean (and sd) over 5 seeds.

Uncertainty: 95% CIs for coverage use a day-block bootstrap (2,000 resamples of days). Methods are compared with a Diebold-Mariano-type test on daily mean Winkler differences, with a Newey-West (Bartlett) variance estimate with lag 7. Nine comparisons were made (3 groups x 3 pairs) with no formal correction; with Bonferroni (0.05/9) only the "all" comparison of ACI (gamma = 0.02) against split conformal remains significant. Episode days are not contiguous, so the HAC lag is approximate there (43 days only).

## 6. Reproducibility

Code: `notebooks/02_lightgbm.ipynb`, `03_lightgbm_roll.ipynb`, `04_conformal.ipynb`, `03_stats.ipynb`. Results: `results/*.csv`. Figures: `python scripts/make_figures.py` regenerates all figures from `results/` without manual editing. Environment: `environment.yml` (versions not yet pinned).

## 7. Known limitations

- One station; one split; the episode definition is provisional.
- Seeds vary only LightGBM randomness, not the data split.
- Coverage is marginal within each group; conditional coverage by PM2.5 level is reported separately (split conformal covers 27% of hours with forecast > 150 ug/m3, ACI 84%).
- ERA5 features and the GRU model are not yet included.
