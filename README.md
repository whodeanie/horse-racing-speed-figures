# horse-racing-speed-figures

Computes Beyer-style speed figures from race results. Normalizes raw final time for
track condition, distance, and class so two horses running at different tracks on
different days are directly comparable on a single 0 to 130 scale.

> Educational analytics tool. Not financial advice. Past performance does not
> predict future results.

## Why I built this

Speed figures are a classic, beautiful application of regression and normalization.
The math is simple but the data work is delightful: timing math that handles
furlongs vs meters, track variants that measure how fast a surface ran on a given
day, and class adjustments that compare a $20K claimer to a Grade 1 stakes. Showing
this end-to-end on real-ish data demonstrates the kind of careful feature
engineering Applied AI work demands.

## What it does

1. Reads a CSV of race results with columns: date, track, race_number, distance_f,
   surface, condition, purse, finishers (list of horse, finish_pos, time_seconds).
2. Computes a daily track variant per (track, surface, condition) by regressing
   final time against distance for the day.
3. Builds par times by class using a small, configurable class ladder.
4. Outputs a speed figure per horse per race, scaled to roughly 0 to 130 like
   Beyer figures.

## Technical interesting bits

* **Track variant by least squares.** For each (track, day, surface, condition),
  fit `time = a + b * distance + epsilon`. The residual mean for that day is the
  variant. Add it to every horse's adjusted time before figure conversion.
* **Class ladder is data, not code.** `data/class_pars.csv` contains base par
  times by purse band and distance. Easy to tune; no recompile.
* **Distance normalization to 6 furlongs.** Every race is converted to a
  6-furlong-equivalent time using a published Quirin-style speed rating
  conversion table. This is the part that makes apples-to-apples comparison
  possible.
* **Pure functions, easy tests.** No global state, no implicit time zones.

## Run it locally

Requires Python 3.11+.

```bash
pip install -r requirements.txt
python -m src.cli data/sample_card.csv --out report.html
open report.html
```

A pre-built sample card with synthetic but plausible numbers is in `data/`.

## Sample output (text)

```
Horse                    Finish   AdjTime   SpeedFig
True North               1        69.20     94
Hidden Gem               2        69.41     91
Lone Pine                3        70.05     85
```

The HTML report includes a comparison plot of speed figures across the card.

## Project layout

```
src/
  io_csv.py          # parse race result CSVs
  variant.py         # track variant fit
  conversion.py      # distance-to-6f normalization tables
  par.py             # class par lookups
  figure.py          # final speed figure formula
  cli.py             # entrypoint
data/
  class_pars.csv     # purse band x distance par table
  conversion.csv     # speed rating equivalents by distance
  sample_card.csv
tests/
```

## Disclaimer

Educational. The class ladder is illustrative; real Beyer figures use proprietary
class data Andrew Beyer himself does not publish. Use this as a demonstration of
the technique, not a wagering tool.
