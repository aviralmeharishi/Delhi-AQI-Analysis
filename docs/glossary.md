# Glossary

Words used in the notebooks and write-ups, in plain language.

**AQI (Air Quality Index).** One number from 0 to 500 that sums up how bad the air is. Higher is worse. This project uses the Indian CPCB version of the scale.

**CPCB.** The Central Pollution Control Board, the government body that defines the Indian AQI scale and its breakpoints.

**Categories.** Good (0 to 50), Satisfactory (51 to 100), Moderate (101 to 200), Poor (201 to 300), Very Poor (301 to 400), Severe (401 to 500).

**PM2.5.** Particles smaller than 2.5 micrometres. They are fine enough to reach deep into the lungs. Smoke is a major source, and it is the main pollutant in Delhi's winter.

**PM10.** Particles smaller than 10 micrometres. Mostly coarse dust. It leads the AQI in the drier months.

**NO2, SO2, CO, O3.** Nitrogen dioxide, sulphur dioxide, carbon monoxide and ozone. They are gases. Vehicles, industry and sunlight chemistry produce them.

**µg/m³ and mg/m³.** Micrograms and milligrams of a pollutant in one cubic metre of air. The CPCB breakpoints are written in these units, so gas readings in ppb are converted first.

**ppb.** Parts per billion. Some sensors report gases this way.

**Sub-index.** The AQI value you get from one pollutant alone. A day has six of them, and the highest one becomes that day's AQI.

**Main pollutant.** The pollutant whose sub-index was the highest on a day.

**OpenAQ.** An open platform that collects air quality data published by government and other stations. It is where all the readings in this project come from.

**Coverage.** The share of a day for which a sensor actually reported. This project keeps readings with at least 75% coverage.

**Baseline.** A deliberately simple prediction to beat. Here it is "tomorrow equals today". A model is only useful if it does better.

**MAE (mean absolute error).** The average size of the prediction errors, in the same unit as the thing predicted. Lower is better.

**Mann-Whitney and Kruskal-Wallis.** Two statistical tests that do not assume the data is bell-shaped. The first compares two groups (Oct to Nov 2025 and 2026), the second compares several (the seven weekdays).
