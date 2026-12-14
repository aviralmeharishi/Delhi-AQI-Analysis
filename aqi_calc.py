import numpy as np
import pandas as pd

AQI_POINTS = [0, 50, 100, 200, 300, 400, 500]

BREAKS = {
    "pm25": [0, 30, 60, 90, 120, 250, 380],
    "pm10": [0, 50, 100, 250, 350, 430, 510],
    "no2": [0, 40, 80, 180, 280, 400, 520],
    "so2": [0, 40, 80, 380, 800, 1600, 2000],
    "o3": [0, 50, 100, 168, 208, 748, 1000],
    "co": [0, 1, 2, 10, 17, 34, 50],
}

UNIT_FACTORS = {"no2": 1.88, "so2": 2.62, "co": 1.145 / 1000}

NAMES = ["Good", "Satisfactory", "Moderate", "Poor", "Very Poor", "Severe"]


def to_cpcb_units(daily):
    conc = daily[list(BREAKS)].copy()
    for pollutant, factor in UNIT_FACTORS.items():
        conc[pollutant] = conc[pollutant] * factor
    return conc


def sub_indices(conc):
    return pd.DataFrame(
        {p: np.interp(conc[p], BREAKS[p], AQI_POINTS) for p in BREAKS},
        index=conc.index,
    )


def daily_aqi(daily, need_pm25=True):
    conc = to_cpcb_units(daily)
    sub = sub_indices(conc)
    aqi = sub.max(axis=1)
    if need_pm25:
        aqi = aqi.where(conc["pm25"].notna())
    has_value = aqi.notna()
    main = pd.Series(np.nan, index=sub.index, dtype=object)
    main[has_value] = sub[has_value].idxmax(axis=1)
    return pd.DataFrame({"aqi": aqi.round(), "main_pollutant": main})


def category(aqi):
    return pd.cut(aqi, [-1, 50, 100, 200, 300, 400, 500], labels=NAMES)
