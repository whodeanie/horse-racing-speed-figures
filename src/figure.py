"""
Compute the final speed figure per horse.

Formula:
    adjusted_time = horse_time + variant_seconds + condition_adjust
    deviation_from_par = par_seconds - adjusted_time      (positive = faster than par)
    fifths = deviation_from_par * 5
    speed_figure = 100 + fifths * fig_per_fifth(distance)

The constant 100 is the Beyer-style "par equals 100" anchor. A horse running
exactly par at par class earns ~100; faster goes up, slower goes down.
"""
from __future__ import annotations

import pandas as pd

from src.conversion import fig_per_fifth
from src.par import purse_to_band

CONDITION_ADJUST: dict[str, float] = {
    "fast": 0.0,
    "good": 0.4,   # slightly slower
    "muddy": 1.2,
    "sloppy": 1.0,
    "yielding": 1.0,
    "soft": 1.4,
    "firm": 0.0,
}


def compute(
    races: pd.DataFrame,
    par_lookup: pd.DataFrame,
    variant_seconds: float,
) -> pd.DataFrame:
    df = races.copy()
    df["purse_band"] = df["purse"].apply(purse_to_band)
    df = df.merge(par_lookup, on=["distance_f", "purse_band"], how="left")
    df["condition_adjust"] = df["condition"].str.lower().map(CONDITION_ADJUST).fillna(0.0)
    df["adj_time"] = df["time_seconds"] + variant_seconds / 5.0 + df["condition_adjust"]
    df["dev_par"] = df["par_seconds"] - df["adj_time"]
    df["fifths"] = df["dev_par"] * 5.0
    df["fig_per_fifth"] = df["distance_f"].apply(fig_per_fifth)
    df["speed_figure"] = (100 + df["fifths"] * df["fig_per_fifth"]).round().astype("Int64")
    return df[
        [
            "race_number",
            "horse",
            "finish_pos",
            "time_seconds",
            "adj_time",
            "speed_figure",
        ]
    ]
