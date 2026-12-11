# Air quality of Indian cities

One notebook that works for any city. It downloads government station data from [OpenAQ](https://openaq.org), cleans it, works out a daily AQI, draws the charts, runs a few statistical tests and tries to predict tomorrow's PM2.5.

## Cities

| City | Period | What stood out |
|---|---|---|
| [Delhi](delhi/) | Oct 2025 to Dec 2026 | Nov and Dec 2025 averaged AQI 370+. Diwali 2026 was cleaner than Diwali 2025. |

## Add a city

1. Copy [`template/AQI_Template.ipynb`](template/AQI_Template.ipynb) into a new folder, for example `jaipur/`.
2. Open it in Google Colab and change the settings cell:
   - `city`: the name as it appears in station names (for example `"Jaipur"`).
   - `bbox`: a box around the city as `west,south,east,north`.
   - `agencies`: the agency names that appear in the station names. Use `[]` to keep every station in the city.
   - `start` and `end`: `start` should be 1 October, because the Diwali comparison and year labels assume it.
3. Add your OpenAQ API key as a Colab secret named `OPENAQ_API_KEY`, then run the cells from top to bottom.
4. Save the executed notebook and its charts in the city folder and add a short README there.

## Setup

Python with pandas, NumPy, SciPy, scikit-learn, matplotlib and seaborn (`requirements.txt`). It is written for Google Colab, with Google Drive used to keep the downloaded data.
