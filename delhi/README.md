# Delhi air quality, Oct 2025 to Dec 2026

How bad is Delhi's air, when is it bad, and why? I took raw readings from 39 government stations for 14 months (two Diwali seasons) and worked out the AQI myself.

<p align="center"><img src="assets/aqi-7day.png" alt="Delhi AQI, 7-day average" width="95%"></p>

The worst months were **November and December 2025**: average AQI of 377 and 371, with about 30 days in each above 300. The best were **August and September 2026**, at around 96 to 99.

## What I found

**1. The bad air is a winter problem.** Each box below is one day. From November to January it is red and maroon almost without a break. From March to September it is mostly yellow.

<p align="center"><img src="assets/aqi-heatmap.png" alt="Delhi AQI, day by day" width="95%"></p>

**2. Winter smog is PM2.5, summer dirt is PM10.** The AQI is set by whichever pollutant is worst that day. In Nov, Dec and Jan that is almost always PM2.5 (fine smoke particles). From March to September it is mostly PM10 (coarse dust).

<p align="center"><img src="assets/main-pollutant.png" alt="Which pollutant set the AQI" width="95%"></p>

**3. Diwali 2026 was better than Diwali 2025.** Comparing 1 Oct to 30 Nov in both years:

| | Days with data | Mean AQI | Days above 300 | Peak AQI |
|---|---|---|---|---|
| 2025 | 61 | 301 | 67% | 494 |
| 2026 | 57 | 256 | 42% | 422 |

A statistical test (Mann-Whitney, p = 0.0115) says this gap is unlikely to be luck. 2026 has 4 fewer days of data, so treat it with some care.

<p align="center"><img src="assets/two-years.png" alt="Same two months a year apart" width="70%"></p>

**4. The day of the week makes no difference.** Average AQI is 200 to 214 on every weekday.

<details>
<summary>More charts</summary>

<p align="center"><img src="assets/stripes.png" width="95%"></p>
<p align="center"><img src="assets/aqi-by-season.png" width="48%"> <img src="assets/aqi-categories.png" width="48%"></p>
<p align="center"><img src="assets/aqi-by-month.png" width="95%"></p>
<p align="center"><img src="assets/stations.png" width="48%"> <img src="assets/month-radial.png" width="40%"></p>
<p align="center"><img src="assets/tomorrow-matrix.png" width="48%"></p>

</details>

## Can I predict tomorrow's PM2.5?

I trained on days before 1 Oct 2026 and tested on the 61 days after, using mean absolute error (lower is better).

| Model | Error (µg/m³) |
|---|---|
| Tomorrow = today | 22.2 |
| Random Forest | 26.2 |
| KNN | 35.3 |

None of the models beat simply guessing that tomorrow will be like today. Delhi's air changes slowly from day to day, and one year of data (about 360 training days) is too little to learn anything better.

<p align="center"><img src="assets/prediction.png" alt="Predicted vs actual PM2.5" width="95%"></p>

## How it was made

1. **Download** daily readings from the OpenAQ API: 225 sensors at 39 government stations, about 91,000 readings.
2. **Clean**: removed 4 sensors with too few days, readings with under 75% coverage, and negative values. 71,291 readings are left.
3. **One number per day**: the average of all stations. Gaps up to 3 days are filled by interpolation, longer gaps are left empty in the charts.
4. **AQI**: each pollutant is converted to the Indian CPCB scale and the worst one is the day's AQI. 408 of the 427 days have an AQI.

**Why it won't match your phone app:** this is an approximation. CPCB uses 8-hour averages for ozone and CO, but I only have daily averages. Averaging 39 stations also smooths out peaks, so the single-station readings of 800 that apps show will not appear here. The official scale stops at 500.

The notebook is `Delhi_AQI_Analysis.ipynb`. For another city, use the [template](../template/).
