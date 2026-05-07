"""CLI: python -m src.cli data/sample_card.csv --out report.html"""
from __future__ import annotations

import argparse
from pathlib import Path

from jinja2 import Template

from src.figure import compute
from src.io_csv import load
from src.par import load_pars, purse_to_band
from src.variant import daily_variant

HTML = Template(
    """
<!doctype html>
<html><head><meta charset="utf-8"><title>Speed figures: {{ track }} {{ date }}</title>
<style>
  body { font-family: -apple-system, system-ui, sans-serif; max-width: 720px; margin: 40px auto; padding: 0 16px; }
  h1 { font-size: 24px; }
  table { border-collapse: collapse; width: 100%; margin-top: 12px; }
  th, td { padding: 6px 10px; border-bottom: 1px solid #eee; text-align: left; }
  th { background: #fafafa; }
  .fig { font-weight: 600; }
  .meta { color: #666; font-size: 14px; }
  .race { margin-top: 32px; }
</style></head><body>
<h1>Speed figures: {{ track }} {{ date }}</h1>
<p class="meta">Daily variant: {{ '%+.1f' % variant }} fifths. Educational analytics, not financial advice.</p>
{% for race_no, group in races %}
  <div class="race">
    <h3>Race {{ race_no }}</h3>
    <table>
      <tr><th>Finish</th><th>Horse</th><th>Time</th><th>Adj time</th><th>Figure</th></tr>
      {% for row in group %}
        <tr>
          <td>{{ row.finish_pos }}</td>
          <td>{{ row.horse }}</td>
          <td>{{ '%.2f' % row.time_seconds }}</td>
          <td>{{ '%.2f' % row.adj_time }}</td>
          <td class="fig">{{ row.speed_figure }}</td>
        </tr>
      {% endfor %}
    </table>
  </div>
{% endfor %}
</body></html>
"""
)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("input")
    p.add_argument("--out", default="report.html")
    args = p.parse_args()

    card = load(args.input)
    races = card.races.copy()
    races["purse_band"] = races["purse"].apply(purse_to_band)

    pars = load_pars()
    variant = daily_variant(races, pars)
    figs = compute(races, pars, variant_seconds=variant)

    grouped = [(rno, sub.to_dict("records")) for rno, sub in figs.groupby("race_number")]
    out = HTML.render(
        track=card.track,
        date=card.date.date(),
        variant=variant,
        races=grouped,
    )
    Path(args.out).write_text(out)
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
