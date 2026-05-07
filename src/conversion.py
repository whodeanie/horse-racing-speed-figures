"""
Distance-to-6f conversion table. Quirin-style speed rating uses a fixed table
mapping each distance to a "seconds per length" factor and a normalization
target. Values below are illustrative, calibrated to roughly produce 0..130
figures for typical pro-level outputs.
"""
from __future__ import annotations

# distance_f -> (length_seconds, six_f_equivalent_offset)
# Based on a published Quirin table, abbreviated.
TABLE: dict[float, tuple[float, float]] = {
    4.5: (0.18, -8.5),
    5.0: (0.18, -5.5),
    5.5: (0.18, -2.7),
    6.0: (0.18, 0.0),
    6.5: (0.17, 2.6),
    7.0: (0.17, 5.2),
    8.0: (0.16, 10.4),
    8.5: (0.16, 13.0),
    9.0: (0.16, 15.6),
    10.0: (0.15, 21.0),
}


def length_seconds(distance_f: float) -> float:
    """Seconds per length at a given distance."""
    if distance_f in TABLE:
        return TABLE[distance_f][0]
    nearest = min(TABLE, key=lambda k: abs(k - distance_f))
    return TABLE[nearest][0]


def six_f_offset(distance_f: float) -> float:
    """Add this many seconds to 6f par to get par at this distance."""
    if distance_f in TABLE:
        return TABLE[distance_f][1]
    nearest = min(TABLE, key=lambda k: abs(k - distance_f))
    return TABLE[nearest][1]


def fig_per_fifth(distance_f: float) -> float:
    """How many speed-figure points one fifth of a second is worth at distance."""
    # Sprint races (<=7f) compress more figures into time deltas than routes.
    if distance_f <= 7:
        return 2.5
    if distance_f <= 8.5:
        return 2.2
    return 1.9
