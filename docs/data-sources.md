# Where the data comes from

**Source.** [OpenAQ](https://openaq.org), through its v3 API. OpenAQ collects readings that government and research stations publish. Credit goes to OpenAQ and to the agencies behind the stations.

**Which stations (Delhi).** Every station inside the box `76.84,28.40,77.35,28.88` whose name contains "Delhi" and whose agency is one of CPCB, DPCC, IITM or IMD. That gave 39 stations and 225 sensors.

**Window.** 1 Oct 2025 to 1 Dec 2026, 427 days.

**What is downloaded.** Daily averages per sensor from the `/sensors/{id}/measurements/daily` endpoint, for six pollutants: PM2.5, PM10, NO2, SO2, CO and O3. Each reading carries the share of the day that the sensor reported (coverage).

**Cleaning rules.**

| Step | Rule |
|---|---|
| Weak sensors | Sensors with too few days are removed (4 of them) |
| Coverage | Only readings with at least 75% coverage are kept |
| Negative values | Dropped, because they are sensor faults |
| Gaps | Up to 3 days are filled by interpolation, longer gaps stay empty |

**Units.** NO2 and SO2 arrive in ppb and are converted to µg/m³ (x 1.88 and x 2.62). CO arrives in ppb and becomes mg/m³ (x 1.145 / 1000). PM2.5, PM10 and O3 are already in µg/m³.

**Results folder.** `delhi/results/` holds the summary tables as CSV. The raw OpenAQ downloads and the local SQLite file are not stored in the repo, because the notebook rebuilds them from the API.

**Check the terms.** Data licences can differ by source. If you reuse the charts or tables, credit OpenAQ and the original agencies, and read OpenAQ's own terms first.
