<p align="center"><img src="assets/hero.svg" alt="Delhi, one breath at a time" width="100%"></p>

# In Nov 2025, 29 of 30 days were "Very Poor" or worse

Delhi's air is famous for being bad. I wanted to know *how* bad, *when*, and *why*, so I skipped the ready-made AQI feeds. I downloaded raw readings from 39 government stations, cleaned them, and worked out the AQI myself.

<p align="center"><img src="assets/monthly-aqi.png" alt="Average AQI by month" width="95%"></p>

> **Worst months:** Nov 2025 (average AQI 377) and Dec 2025 (371).
> **Best months:** Aug and Sep 2026, at about 96 to 99. That is a fourfold swing within one year.

## Four things the data says

### 1. It is a winter problem
Each box is one day. November to January is red and maroon almost without a break. March to September is mostly yellow.

<p align="center"><img src="assets/aqi-heatmap.png" alt="Delhi AQI, day by day" width="95%"></p>

<p align="center"><img src="assets/days-over-300.png" alt="Days with AQI above 300, by month" width="95%"></p>

### 2. Winter smog is PM2.5, summer dirt is PM10
The AQI follows whichever pollutant is worst that day. In Nov, Dec and Jan that is almost always **PM2.5** (fine smoke particles). From March to September it is mostly **PM10** (coarse dust).

<p align="center"><img src="assets/main-pollutant.png" alt="Which pollutant set the AQI" width="95%"></p>


### 3. Oct to Nov 2026 was cleaner than the same two months in 2025

| 1 Oct to 30 Nov | Days with data | Mean AQI | Days above 300 | Peak AQI |
|---|---|---|---|---|
| 2025 | 61 | 301 | 67% | 494 |
| 2026 | 57 | 256 | 42% | 422 |

A Mann-Whitney test gives p = 0.0115, so this gap is unlikely to be luck. (2026 has 4 fewer days of data, so read it with some care.) The 2026 peak, 8 Nov, is Diwali night.

<p align="center"><img src="assets/oct-nov-compare.png" alt="Oct-Nov 2025 against Oct-Nov 2026" width="95%"></p>

### 4. The day of the week does not matter
Average AQI is 200 to 214 on every weekday. Delhi does not breathe easier on Sundays.

<details>
<summary><b>More charts</b></summary>

<p align="center"><img src="assets/two-years.png" width="70%"></p>
<p align="center"><img src="assets/spiral.png" width="48%"> <img src="assets/month-radial.png" width="40%"></p>
<p align="center"><img src="assets/pm25-ridgeline.png" width="75%"></p>
<p align="center"><img src="assets/pollutant-peaks.png" width="75%"></p>
<p align="center"><img src="assets/aqi-7day.png" width="95%"></p>
<p align="center"><img src="assets/stripes.png" width="95%"></p>
<p align="center"><img src="assets/aqi-by-season.png" width="48%"> <img src="assets/aqi-categories.png" width="48%"></p>
<p align="center"><img src="assets/aqi-by-month.png" width="95%"></p>
<p align="center"><img src="assets/stations.png" width="48%"></p>
<p align="center"><img src="assets/tomorrow-matrix.png" width="48%"></p>

</details>

## Can a model predict tomorrow's PM2.5?

I trained on days before 1 Oct 2026 and tested on the 61 days after. The score is mean absolute error, so lower is better.

| Model | Error (µg/m³) |
|---|---|
| **Tomorrow = today** | **22.2** |
| Random Forest | 26.2 |
| KNN | 35.3 |

**The lazy guess beat both models.** Delhi's air changes slowly from day to day, and one year (about 360 training days) is too little data to learn anything better. That is a result too: a model has to beat the simple baseline before it earns a place.

<p align="center"><img src="assets/prediction.png" alt="Predicted vs actual PM2.5" width="95%"></p>

## How it was made

1. **Download.** Daily readings from the OpenAQ API: 225 sensors at 39 government stations, about 91,000 readings.
2. **Clean.** Removed 4 sensors with too few days, readings with under 75% coverage, and negative values. 71,291 readings remain.
3. **One number per day.** The average of all stations. Gaps up to 3 days are filled by interpolation; longer gaps stay empty in the charts.
4. **AQI.** Each pollutant is converted to the Indian CPCB scale and the worst one is the day's AQI. 408 of 427 days have one.

**Why it will not match your phone app:** this is an approximation. CPCB uses 8-hour averages for ozone and CO, but I only have daily averages. Averaging 39 stations also smooths out peaks, so the single-station readings of 800 that apps show will not appear here. The official scale stops at 500.

## Files

| | |
|---|---|
| `ANALYSIS.md` | The written analysis: method, findings, limits |
| `Delhi_AQI_Analysis.ipynb` | The full notebook with outputs |
| `results/` | Monthly table, Oct to Nov comparison, worst days and model scores as CSV |
| `assets/` | Charts used above |

Want the full write-up? Read the [analysis](ANALYSIS.md). Want another city? Use the [template](../template/).
