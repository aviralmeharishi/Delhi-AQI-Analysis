# Adding a city

Each city lives in its own folder, named in lower case: `delhi/`, `lucknow/`, `jaipur/`.

1. Copy `template/AQI_Template.ipynb` into the new folder and rename it, for example `Lucknow_AQI_Analysis.ipynb`.
2. Edit the settings cell: `city`, `bbox`, `agencies`, `start`, `end`. The [template README](template/README.md) explains each one.
3. Add your OpenAQ API key as a Colab secret named `OPENAQ_API_KEY`, then run the notebook from top to bottom.
4. Save the executed notebook so its outputs show on GitHub.

A finished city folder has:

| | |
|---|---|
| The executed notebook | With outputs, and the section headings from the template |
| `assets/` | The charts used in the README |
| `results/` | Monthly summary, year comparison, worst days and model scores as CSV |
| `README.md` | The finding that stands out, three or four charts, and the prediction result |
| `ANALYSIS.md` | Optional, the longer write-up |

Then add a row for the city to the table in the main README.

**Be honest about the result.** If a model does not beat "tomorrow equals today", say so. If a city has only a few stations or a short window, say that too.
