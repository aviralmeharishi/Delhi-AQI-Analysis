# Delhi AQI: the analysis

This is the written version of the notebook. The README shows the charts; this file explains what I did, what I found, and where I would not trust my own numbers.

**The question:** how bad is Delhi's air across a full year, when is it bad, which pollutant is behind it, and can tomorrow's PM2.5 be predicted from today's?

**The short answer:**

- It is a winter problem. November and December 2025 averaged AQI 377 and 371, against about 96 to 99 in August and September 2026.
- Winter smog is mostly PM2.5. Summer is mostly PM10 dust.
- Oct to Nov 2026 was cleaner than the same months in 2025 (mean AQI 256 against 301), and the gap is unlikely to be luck.
- The day of the week makes no difference.
- A simple "tomorrow = today" guess predicted PM2.5 better than a Random Forest or KNN.

## 1. The data

All readings come from the OpenAQ API, which collects what government stations publish. The window is 1 Oct 2025 to 1 Dec 2026, which is 427 days and includes two Diwali periods.

- 225 sensors at 39 stations around Delhi
- six pollutants: PM2.5, PM10, NO2, SO2, CO and O3
- about 91,000 daily readings before cleaning

OpenAQ gives pollutant concentrations, not an AQI. That is why the AQI had to be built by hand (section 3).

## 2. Cleaning

Raw sensor data is messy, so before any chart I did four things:

1. Dropped 4 sensors that reported on too few days.
2. Dropped readings from sensor-days with less than 75% coverage.
3. Dropped negative values, which are sensor faults and not real air.
4. Filled gaps of up to 3 days by interpolation. Longer gaps stay empty in the charts, so the plots never show data that was not measured.

After this, 71,291 readings remain out of about 91,000.

Then all stations are averaged into one value per pollutant per day. This gives a city-wide picture, and it also hides differences between stations.

## 3. Building the AQI

The Indian CPCB scale gives breakpoints for each pollutant. For each day I did this:

1. Converted gas readings from ppb to µg/m³ (NO2 x 1.88, SO2 x 2.62) and CO to mg/m³.
2. Turned each pollutant into a sub-index by interpolating between the CPCB breakpoints.
3. Took the highest sub-index as the day's AQI, and noted which pollutant it came from.

A day needs a PM2.5 reading to get an AQI. 408 of the 427 days qualify.

The categories used in the charts are Good (0 to 50), Satisfactory (51 to 100), Moderate (101 to 200), Poor (201 to 300), Very Poor (301 to 400) and Severe (401 to 500).

## 4. When is it bad?

| Month | Mean AQI | Mean PM2.5 (µg/m³) | Days above 300 |
|---|---|---|---|
| Oct 2025 | 228 | 105 | 12 |
| Nov 2025 | 377 | 219 | 29 |
| Dec 2025 | 371 | 213 | 30 |
| Jan 2026 | 299 | 140 | 16 |
| Feb 2026 | 243 | 105 | 3 |
| Mar 2026 | 169 | 77 | 1 |
| Apr 2026 | 181 | 69 | 2 |
| May 2026 | 150 | 52 | 1 |
| Jun 2026 | 144 | 42 | 0 |
| Jul 2026 | 117 | 39 | 1 |
| Aug 2026 | 96 | 35 | 0 |
| Sep 2026 | 99 | 38 | 0 |
| Oct 2026 | 175 | 74 | 1 |
| Nov 2026 | 329 | 168 | 23 |

Dec 2026 is left out because the data ends on 1 Dec.

Three things stand out.

- **The bad season is short and sharp.** Nov and Dec 2025 had 29 and 30 days above AQI 300. Five months later (Apr 2026) the count was 2.
- **The best months are still not clean.** Aug and Sep 2026 sit just under 100, which is the top of "Satisfactory". Even the cleanest months are not clean.
- **The swing is fourfold** between the worst month (Nov 2025, 377) and the best (Aug 2026, 96).

<p align="center"><img src="assets/monthly-aqi.png" alt="Average AQI by month" width="90%"></p>

## 5. Which pollutant is responsible?

The AQI is the worst of the six sub-indices, so every day has a "main pollutant". Counting them by month shows two seasons:

- **Nov to Jan: PM2.5.** Fine particles from smoke and combustion decide the AQI almost every day.
- **Mar to Sep: PM10.** Coarse dust takes over once the smoke season ends.

The worst days in the data show the same split. The two days that hit the 500 cap (13 and 14 Dec 2025) were led by PM10 and PM2.5, and the next two worst (11 and 12 Nov 2025, AQI 451 and 494) were both PM10.

So PM2.5 is the winter story, but a single very bad day can come from dust too.

<p align="center"><img src="assets/main-pollutant.png" alt="Which pollutant set the AQI" width="90%"></p>

## 6. Was Oct to Nov 2026 better than 2025?

Both years cover the same two months (1 Oct to 30 Nov), so this is a fair comparison.

| | Days with data | Mean AQI | Days above 300 | Peak AQI | Peak day |
|---|---|---|---|---|---|
| 2025 | 61 | 301 | 67.2% | 494 | 12 Nov |
| 2026 | 57 | 256 | 42.1% | 422 | 8 Nov |

I used a Mann-Whitney test on the daily AQI of the two years, because AQI is not normally distributed. It gave **p = 0.0115**, so a gap this big is unlikely to be chance.

Two cautions:

- 2026 has 4 fewer days of data, so the comparison is slightly less solid than the table suggests.
- Diwali fell on 20 Oct in 2025 but the 2025 peak came on 12 Nov, three weeks later. In 2026 the peak (8 Nov) was Diwali night itself. So "Diwali made it worse" is not what this data shows for 2025, and one year of each cannot say what drove the difference. Weather and rainfall are not in this dataset.

<p align="center"><img src="assets/oct-nov-compare.png" alt="Oct-Nov 2025 against Oct-Nov 2026" width="90%"></p>

## 7. Does the day of the week matter?

Traffic and office activity follow the week, so a weekday effect is plausible. I grouped the daily AQI by weekday and ran a Kruskal-Wallis test.

The weekday averages sit between 200 and 214, and the test gives **p = 0.986**. There is no weekday effect in this data. Whatever drives Delhi's AQI is much bigger than the weekly traffic pattern.

## 8. Can tomorrow's PM2.5 be predicted?

The target is next-day PM2.5 for the whole city. I trained on days before 1 Oct 2026 and tested on the 61 days after, so the test set is genuinely in the future of the training set. The metric is mean absolute error in µg/m³.

I tried three things:

| Model | Error (µg/m³) |
|---|---|
| **Tomorrow = today** | **22.2** |
| Random Forest | 26.2 |
| KNN (k = 10) | 35.3 |

For KNN, k was chosen with time-series cross-validation, not a random split, so no future days leaked into the training folds.

**The baseline won.** Predicting that tomorrow equals today beat both models. Day-to-day change in Delhi's PM2.5 is small compared with the model error, and about 360 training days is too little to learn weather-driven swings. As categories, both the baseline and the Random Forest got about 59% of days right.

This is a result I am comfortable reporting. A model has to beat the simplest guess before it earns a place, and here it did not.

<p align="center"><img src="assets/prediction.png" alt="Predicted vs actual PM2.5" width="90%"></p>

## 9. Limits

These are the places where I would not lean on the numbers.

- **The AQI is an approximation.** CPCB uses 8-hour averages for ozone and CO, and I only have daily means. Phone apps show single-station hourly readings, which can reach 800. The official scale stops at 500, so the two will not match.
- **City-wide averaging smooths peaks.** Averaging 39 stations hides the worst neighbourhoods.
- **One year of data.** The year-over-year result compares one Oct to Nov against another. It says 2026 was cleaner, not why, and it says nothing about a trend.
- **No weather.** Wind, temperature, rain and stubble burning are not in the dataset, and they drive a lot of the variation.
- **A few days have no AQI.** 19 of the 427 days had no PM2.5 reading and are left out of the AQI charts.

## 10. What I would do next

- Add weather (wind speed, temperature, rainfall) and test whether it lets a model beat "tomorrow = today".
- Collect more winters. Two or three years would make a year-over-year comparison much stronger.
- Look at stations one by one, to find which parts of the city carry the most PM2.5.
- Run the same notebook on other cities. The [template](../template/) is set up for that: change the city, bounding box and dates, and everything else follows.
