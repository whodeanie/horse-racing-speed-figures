"""Tests for figure computation."""
from __future__ import annotations

import pandas as pd

from src.figure import compute
from src.par import load_pars, purse_to_band


def test_purse_to_band_buckets() -> None:
    assert purse_to_band(15_000) == "claiming_low"
    assert purse_to_band(45_000) == "claiming_mid"
    assert purse_to_band(75_000) == "allowance"
    assert purse_to_band(200_000) == "stakes_g3"
    assert purse_to_band(500_000) == "stakes_g2"
    assert purse_to_band(1_000_000) == "stakes_g1"


def test_winner_above_par_gets_above_100() -> None:
    pars = load_pars()
    races = pd.DataFrame(
        [
            {
                "race_number": 1,
                "distance_f": 6.0,
                "surface": "dirt",
                "condition": "fast",
                "purse": 75_000,
                "horse": "Faster",
                "finish_pos": 1,
                "time_seconds": 68.6,  # 1.2s faster than allowance par 69.8
            }
        ]
    )
    df = compute(races, pars, variant_seconds=0.0)
    assert int(df["speed_figure"].iloc[0]) > 100


def test_slower_than_par_gets_below_100() -> None:
    pars = load_pars()
    races = pd.DataFrame(
        [
            {
                "race_number": 1,
                "distance_f": 6.0,
                "surface": "dirt",
                "condition": "fast",
                "purse": 75_000,
                "horse": "Slower",
                "finish_pos": 1,
                "time_seconds": 71.0,  # 1.2s slower than allowance par
            }
        ]
    )
    df = compute(races, pars, variant_seconds=0.0)
    assert int(df["speed_figure"].iloc[0]) < 100
