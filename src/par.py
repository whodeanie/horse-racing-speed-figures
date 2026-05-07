"""Class par table loader."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

DEFAULT_PARS = Path(__file__).resolve().parent.parent / "data" / "class_pars.csv"


def load_pars(path: Path | str = DEFAULT_PARS) -> pd.DataFrame:
    """
    Class par table. Columns: purse_band, distance_f, par_seconds.
    purse_band examples: 'maiden_low', 'allowance', 'stakes_g3', 'stakes_g1'.
    """
    return pd.read_csv(path)


def purse_to_band(purse: float) -> str:
    """Bucket a purse value into a class band."""
    if purse < 25_000:
        return "claiming_low"
    if purse < 50_000:
        return "claiming_mid"
    if purse < 100_000:
        return "allowance"
    if purse < 250_000:
        return "stakes_g3"
    if purse < 750_000:
        return "stakes_g2"
    return "stakes_g1"
