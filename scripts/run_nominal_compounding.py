"""Run the registered ACM-001-001 nominal benchmark comparison."""

import argparse
import csv
from hashlib import sha256
import io
import json
from math import exp, isclose, prod
from pathlib import Path
from statistics import mean, quantiles

from src.simulator import Month, Portfolio, rolling_simulations

MANIFEST = Path(__file__).resolve().parents[1] / "data/metadata/acm-000-001-2026-12-08.json"
ASSETS = ("equity", "bills")
START = 100


def compare(months, horizon):
    runs = [rolling_simulations(months, Portfolio(START, {asset: 1}, {}), horizon)
            for asset in ASSETS]
    terminal = {asset: [] for asset in ASSETS}
    differences = []
    wins = 0
    for start, pair in enumerate(zip(*runs, strict=True)):
        for asset, result in zip(ASSETS, pair, strict=True):
            wealth = result.points[-1].wealth
            direct = START * prod(1 + month.returns[asset]
                                  for month in months[start:start + horizon])
            if not isclose(wealth, direct, rel_tol=1e-12, abs_tol=0):
                raise ValueError("Simulator and direct compounding disagree")
            terminal[asset].append(wealth)
        if all(result.points[-1].wealth > 0 for result in pair):
            differences.append(pair[0].log_growth - pair[1].log_growth)
        wins += terminal["equity"][-1] > terminal["bills"][-1]

    count = len(terminal["equity"])
    advantage = mean(differences) if len(differences) == count else None
    distributions = {}
    for asset, wealth in terminal.items():
        cuts = quantiles(wealth, n=20, method="inclusive")
        distributions[asset] = dict(min=min(wealth), p05=cuts[0], median=cuts[9],
                                    p95=cuts[18], max=max(wealth), ruin=wealth.count(0))
    return dict(months=horizon, windows=count, mean_paired_log_advantage=advantage,
                equivalent_wealth_ratio=None if advantage is None else exp(advantage),
                equity_wins=wins, terminal_usd=distributions)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("monthly_csv", type=Path)
    args = parser.parse_args()
    raw = args.monthly_csv.read_bytes()
    fingerprint = sha256(raw).hexdigest()
    expected = json.loads(MANIFEST.read_text(encoding="utf-8"))["output"]
    if fingerprint != expected["sha256"]:
        raise ValueError("Input differs from the registered snapshot")
    rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8"))))
    if len(rows) != expected["rows"] or len(rows) - 120 + 1 != 1084:
        raise ValueError("Unexpected primary window count")

    months = [Month(row["month"], {"equity": float(row["market_return_usd"]),
                                  "bills": float(row["treasury_bill_return_usd"])})
              for row in rows]
    full = {horizon: compare(months, horizon) for horizon in (120, 12, 60)}
    early = [month for month in months if month.date <= "1975-12"]
    late = [month for month in months if month.date >= "1976-01"]
    split = {"1926-07_to_1975-12": compare(early, 120),
             "1976-01_to_2026-09": compare(late, 120)}
    monthly = {}
    for asset in ASSETS:
        returns = [month.returns[asset] for month in months]
        result = rolling_simulations(months, Portfolio(START, {asset: 1}, {}), len(months))
        monthly[asset] = dict(arithmetic=mean(returns),
                              geometric=exp(next(result).log_growth / len(returns)) - 1)

    print(json.dumps(dict(input_sha256=fingerprint, full=full, split=split,
                          full_calendar_monthly_returns=monthly), indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
