# Data card: US Embassy Bishkek PM2.5

- **Source:** OpenAQ, station "Bishkek" (location 8827, sensor 25744), provider AirNow
- **Licence:** US Public Domain (cite OpenAQ / AirNow)
- **Downloaded:** 2026-12-10 via OpenAQ API v3 (hourly values)
- **Copy:** Google Drive, internship26/bishkek_pm25_hourly.csv (not stored in the repo)
- **Period:** 2019-10-28 to 2025-03-04 (UTC); the data feed stopped after that date
- **Size:** 38,281 hourly rows; 37,176 with a value; about 20.7% of hours missing
- **Target:** PM2.5, ug/m3; no negative values
- **Timezone:** file has UTC and local time (Asia/Bishkek, UTC+6)
- **Distribution:** mean 30.3, median 15, 75th pct 31, max 855; right-skewed
- **Autocorrelation:** 0.87 (1 h), 0.57 (24 h), 0.38 (168 h)
- **Missing data:** longest gap 744 h from 2023-02-16; also 288 h from 2023-02-02,
  131 h from 2025-01-08, 99 h from 2020-12-10; share missing by year: 2019 6%, 2020 22%,
  2021 31%, 2022 21%, 2023 20%, 2024 14%, 2025 15%
- **Winter means (Nov-Feb), ug/m3:** 2019/20 57.6; 2020/21 95.1; 2021/22 45.6;
  2022/23 91.7; 2023/24 24.9; 2024/25 32.5
- **Splits (proposed, to be agreed with mentor):** chronological; train 2019-10 to 2021-03,
  calibration 2021-04 to 2022-03, test 2022-04 to 2025-03
- **Limitations:** single station; no data after 2025-03-04; February-March 2023 largely
  missing; handling of long gaps to be confirmed
- **Ethics / data policy:** public data, no personal information
