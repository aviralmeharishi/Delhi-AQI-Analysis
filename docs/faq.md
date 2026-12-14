# FAQ

**Why does my phone app show a different AQI?**
Phone apps usually show one station and one hour. This project averages 39 stations over a whole day, which smooths out the peaks. CPCB also uses 8-hour averages for ozone and CO, and only daily averages are available here. The official scale stops at 500, while some apps show higher numbers.

**Is this the official AQI?**
No, it is an approximation built from the same breakpoints. It is good for seeing patterns and comparing months, and not for health decisions on a given day.

**Why does a day have no AQI?**
A day needs a PM2.5 reading to get an AQI. 19 of the 427 Delhi days did not have one, so they are left out of the AQI charts.

**Why is December 2026 missing from some charts?**
The data window ends on 1 Dec 2026, so December has a single day, which is too little to call a month.

**Why did "tomorrow equals today" beat the models?**
Delhi's PM2.5 changes slowly from one day to the next, and about 360 days of training data is too little for a model to learn the weather-driven jumps. See section 8 of the [analysis](../delhi/ANALYSIS.md).

**Do I need a paid API?**
No. The data comes from OpenAQ, which gives out API keys from its website. In Colab, store the key as a secret named `OPENAQ_API_KEY`.

**Can I run it for another city?**
Yes. Copy the [template](../template/AQI_Template.ipynb), change the settings cell, and run it from top to bottom. [CONTRIBUTING.md](../CONTRIBUTING.md) lists what a new city folder should contain.

**Can I use the AQI calculation without the notebook?**
Yes. `aqi_calc.py` has the same conversion as plain functions. Pass it a DataFrame with `pm25`, `pm10`, `no2`, `so2`, `o3` and `co` columns, one row per day, and `daily_aqi` returns the AQI and the main pollutant.
