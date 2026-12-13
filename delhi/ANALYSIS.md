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

