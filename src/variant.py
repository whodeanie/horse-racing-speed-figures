"""
Daily track variant.

For a single (track, day, surface, condition) we expect, given a class par
table, that the average winner runs at par. The variant is the difference
between the day's average winner and the class par, in fifths of a second.
A positive variant means the track ran fast that day; a negative variant
means slow.
"""
from __future__ import annotations

import pandas as pd

FIFTHS_PER_SEC = 5.0


def winners(races: pd.DataFrame) -> pd.DataFrame:
    return races[races["finish_pos"] == 1].copy()


def daily_variant(
    races: pd.DataFrame,
    par_lookup: pd.DataFrame,
) -> float:
    """
    Compute the average difference between winner times and class par,
    converted to fifths of a second. Returns 0 if no winners can be matched
    against the par table.
    """
    w = winners(races)
    if w.empty:
        return 0.0

    merged = w.merge(par_lookup, on=["distance_f", "purse_band"], how="left")
    merged = merged.dropna(subset=["par_seconds"])
    if merged.empty:
        return 0.0

    diffs = merged["par_seconds"] - merged["time_seconds"]
    return float(diffs.mean()) * FIFTHS_PER_SEC
