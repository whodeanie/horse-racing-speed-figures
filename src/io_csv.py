"""CSV ingestion for a single day's card."""
from __future__ import annotations

from dataclasses import dataclass

import pandas as pd


@dataclass
class Card:
    """A day's worth of races at a single track."""

    track: str
    date: pd.Timestamp
    races: pd.DataFrame  # one row per (race_number, horse)


REQUIRED_COLUMNS: tuple[str, ...] = (
    "date",
    "track",
    "race_number",
    "distance_f",
    "surface",
    "condition",
    "purse",
    "horse",
    "finish_pos",
    "time_seconds",
)


def load(path: str) -> Card:
    df = pd.read_csv(path)
    missing = set(REQUIRED_COLUMNS) - set(df.columns)
    if missing:
        raise ValueError(f"missing columns in card CSV: {missing}")
    df["date"] = pd.to_datetime(df["date"])
    track = df["track"].iloc[0]
    date = df["date"].iloc[0]
    return Card(track=track, date=date, races=df)
