# City template

`AQI_Template.ipynb` is the notebook to copy for a new city. Only the settings cell near the top needs editing:

| Setting | What to put |
|---|---|
| `city` | The city as written in station names, for example `"Lucknow"` |
| `bbox` | `west,south,east,north` box around the city |
| `agencies` | Agency names found in the station names, or `[]` to keep all stations |
| `start`, `end` | `start` is 1 October; `end` is the day after the last day you want |

Everything after that (cleaning, AQI, charts, stats, prediction) reads from those settings.

If you only want the AQI calculation, `aqi_calc.py` in the repo root has it as plain functions: `daily_aqi` takes a DataFrame with `pm25`, `pm10`, `no2`, `so2`, `o3` and `co` columns and returns the AQI and main pollutant per day.
