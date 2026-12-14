<p align="center"><img src="delhi/assets/hero.svg" alt="India AQI" width="100%"></p>

# India AQI: one notebook, any city

Government air-quality data from [OpenAQ](https://openaq.org) goes in. A clean daily AQI, charts, statistical tests and a next-day prediction come out. Change one settings cell and the same notebook works for another city.

<p align="center"><a href="delhi/"><img src="delhi/assets/monthly-aqi.png" alt="Average AQI by month" width="95%"></a></p>

<p align="center"><a href="delhi/"><img src="delhi/assets/days-over-300.png" alt="Days with AQI above 300, by month" width="95%"></a></p>

<p align="center"><a href="delhi/"><img src="delhi/assets/oct-nov-compare.png" alt="Oct-Nov 2025 against Oct-Nov 2026" width="95%"></a></p>

## Cities

| City | Period | Headline |
|---|---|---|
| [**Delhi**](delhi/) ([analysis](delhi/ANALYSIS.md)) | Oct 2025 to Dec 2026 | In Nov 2025, 29 of 30 days were above AQI 300. Oct to Nov 2026 was cleaner than 2025. |

More cities are added as folders next to `delhi/`.

## What the notebook does

1. Finds every government station in a box around the city.
2. Downloads daily readings for six pollutants (PM2.5, PM10, NO2, SO2, CO, O3).
3. Cleans them: drops weak sensors, low-coverage readings and negative values.
4. Builds one value per day and converts it to the Indian CPCB AQI.
5. Draws 20+ charts, runs the stats, and tests whether a model can beat "tomorrow = today".

## Add a city

1. Copy [`template/AQI_Template.ipynb`](template/AQI_Template.ipynb) into a new folder, for example `lucknow/`.
2. In Google Colab, edit the settings cell: `city`, `bbox`, `agencies`, `start`, `end`. The [template README](template/) explains each one.
3. Add your OpenAQ API key as a Colab secret named `OPENAQ_API_KEY` and run the notebook from top to bottom.
4. Save the executed notebook and its charts in the city folder with a short README.

The full checklist is in [CONTRIBUTING.md](CONTRIBUTING.md), and you can [request a city](../../issues/new?template=new-city.md) as an issue.

## Reading list

| | |
|---|---|
| [Delhi analysis](delhi/ANALYSIS.md) | Method, findings and limits, section by section |
| [Glossary](docs/glossary.md) | AQI, PM2.5, CPCB and the other terms in plain words |
| [FAQ](docs/faq.md) | Why it differs from your phone app, and other common questions |
| [Data sources](docs/data-sources.md) | Where the readings come from and how they are cleaned |
| [Changelog](CHANGELOG.md) | What changed, by day |
| [`aqi_calc.py`](aqi_calc.py) | The AQI conversion as plain functions you can import |

## Setup

Python with pandas, NumPy, SciPy, scikit-learn, matplotlib and seaborn (`requirements.txt`). Written for Google Colab, with Google Drive used to keep the downloaded data.
