# Task A2: Conformal prediction intervals for PM2.5 forecasts

Research internship, Fall 2026. Track: Air-quality & time-series forecasting.
Intern: Marlen Raimbekov. Mentor: Tauheed Khan.

## Research question
Can split and adaptive conformal prediction intervals give calibrated coverage for PM2.5
forecasts under winter-episode regime shift?

## Data
US Embassy Bishkek PM2.5 (OpenAQ / AirNow, hourly, 2019-10 to 2025-03) and ERA5
meteorology (planned). The data is not stored in this repository.
See [docs/data_card.md](docs/data_card.md) for source, licence, size, gaps and splits.

## Repository structure
- `docs/data_card.md`: data card
- `docs/literature.md`: link to the literature table
- `notebooks/00_hello.ipynb`: environment check
- `notebooks/00_explore.ipynb`: exploratory analysis of the PM2.5 series
- `environment.yml`: Python environment
- `CONTRIBUTORS.md`: contributors

## How to run
1. Create the environment: `conda env create -f environment.yml`, then `conda activate a2-pm25-conformal`
   (or open the notebooks in Google Colab).
2. Get an OpenAQ API key (free, explore.openaq.org) and store it as the secret
   `OPENAQ_KEY` (Colab Secrets) or as an environment variable. Never commit the key.
3. Run `notebooks/00_explore.ipynb` to download and inspect the data.

## Status
Week 1: data downloaded and explored, data card written. Baseline and conformal
experiments are in progress.

## Data and citation
PM2.5 data: US Department of State monitor in Bishkek, distributed via AirNow and OpenAQ
(US Public Domain). Cite OpenAQ and AirNow when using it.
