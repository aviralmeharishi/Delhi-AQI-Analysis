# Delhi Air Quality: one year, 39 stations

Delhi's air over 14 months (1 Oct 2025 to 1 Dec 2026), covering two Diwali seasons, built from raw government sensor readings, not from a ready-made AQI feed.

<p align="center"><img src="assets/aqi-7day.png" alt="Delhi AQI, 7-day average" width="95%"></p>

**What the year looked like:** the worst months were November and December 2025 (average AQI 377 and 371, with 29 and 30 days above 300). The cleanest were August and September 2026 (about 96 to 99).

## Findings

**1. Delhi's bad air is a winter and Diwali problem, and it comes from fine dust.**

<p align="center"><img src="assets/aqi-heatmap.png" alt="Delhi AQI, day by day" width="95%"></p>

Each cell is one day. From Nov to Jan the city is red and maroon almost without a break, while Mar to Sep stays mostly yellow. The grey cells are days with no usable data.

**2. Which pollutant sets the AQI changes with the season.**

<p align="center"><img src="assets/main-pollutant.png" alt="Which pollutant set the AQI" width="95%"></p>

AQI is the worst of its pollutants. In Nov, Dec and Jan that is almost always PM2.5. From Mar to Sep it is mostly PM10 (coarse dust), and PM2.5 barely gets a day.

**3. Diwali 2026 was cleaner than Diwali 2025, and the gap is real.**

<p align="center"><img src="assets/two-years.png" alt="Same two months a year apart" width="70%"></p>

| 1 Oct to 30 Nov | Days with data | Mean AQI | Days above 300 | Peak AQI |
|---|---|---|---|---|
| 2025 | 61 | 301 | 67% | 494 |
| 2026 | 57 | 256 | 42% | 422 |

A Mann-Whitney test gives p = 0.0115, so the drop is unlikely to be chance. The 2026 window has 4 fewer days of data, so read it with some care.

**4. The day of the week does not matter.** Mean AQI is between 200 and 214 on every weekday (Kruskal p = 0.99).

<details>
<summary>More charts</summary>

<p align="center"><img src="assets/stripes.png" width="95%"></p>
<p align="center"><img src="assets/aqi-by-season.png" width="48%"> <img src="assets/aqi-categories.png" width="48%"></p>
<p align="center"><img src="assets/aqi-by-month.png" width="95%"></p>
<p align="center"><img src="assets/stations.png" width="48%"> <img src="assets/month-radial.png" width="40%"></p>
<p align="center"><img src="assets/tomorrow-matrix.png" width="48%"></p>

</details>

## Can tomorrow's PM2.5 be predicted?

<p align="center"><img src="assets/prediction.png" alt="Next-day PM2.5 on unseen days" width="95%"></p>

I trained on days before 1 Oct 2026 and tested on the 61 days after. The measure is mean absolute error (lower is better).

| Model | MAE (µg/m³) |
|---|---|
| Tomorrow = today | 22.2 |
| Random Forest | 26.2 |
| KNN (k = 10) | 35.3 |

**The simple guess won.** Delhi's PM2.5 changes slowly from one day to the next, and one year (about 360 training days) is too little for a model to learn more than that. All of them get the AQI category right about 59% of the time. A model that predicts the daily change instead of the level is a natural next step.

## How it was built

1. **Fetch.** OpenAQ API v3, 225 daily sensors across 39 government stations in Delhi (CPCB, DPCC, IITM, IMD), about 91,000 readings in a SQLite database.
2. **Clean.** Dropped 4 sensors with too few days, readings with under 75% coverage, and negative values. 71,291 readings remain.
3. **City average per day.** The mean across stations. Gaps of up to 3 days are filled by interpolation; longer gaps stay empty in the charts. A separate fully filled copy (`city_full`, month median for the rest) is used only for modelling.
4. **AQI.** Each pollutant is converted to the Indian CPCB scale, and the day's AQI is the highest of them. A day needs PM2.5 to get an AQI: 408 of 427 days qualify.

### Why these numbers will not match your phone app

This AQI is an approximation. CPCB uses 8-hour averages for ozone and CO, but this project has daily means. Also, averaging 39 stations smooths out the peaks, so a single-station hourly reading of 800 (apps often show these) will not appear here, and the official scale itself stops at 500.

## Run it

Open `Delhi_AQI_Analysis.ipynb` in Google Colab, add an OpenAQ API key as a secret named `OPENAQ_API_KEY`, and mount Google Drive when asked. To try another city, change `delhibox`, `start` and `end` in the settings cell.

**Stack:** Python, pandas, NumPy, SciPy, scikit-learn, matplotlib, SQLite.
