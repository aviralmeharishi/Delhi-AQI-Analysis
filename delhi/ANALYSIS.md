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

