"""Run the registered ACM-001-002 purchasing-power and downside comparison."""

import argparse
import csv
from hashlib import sha256
import io
import json
from math import inf, isclose, prod
from pathlib import Path
from statistics import mean, quantiles

from scripts.run_nominal_compounding import ASSETS, MANIFEST, START
from src.simulator import Month, Portfolio, rolling_simulations, simulate


def compare(months, start_cpi, horizon):
    count = len(months) - horizon + 1
    runs = [rolling_simulations(months, Portfolio(START, {asset: 1}, {}), horizon,
                                starting_cpi=start_cpi) for asset in ASSETS]
    values = {asset: [] for asset in ASSETS}
    logs = {asset: [] for asset in ASSETS}
    excluded = []
    for start, pair in enumerate(zip(*runs, strict=True)):
        end = start + horizon - 1
        base = months[start - 1].cpi if start else start_cpi
        final = months[end].cpi
        if base is None or final is None:
            if any(result.points[-1].real_wealth is not None for result in pair):
                raise ValueError("Simulator filled a missing CPI endpoint")
            excluded.append({"first_return": months[start].date, "last_return": months[end].date,
                             "missing_start_cpi": base is None, "missing_end_cpi": final is None})
            continue
        for asset, result in zip(ASSETS, pair, strict=True):
            wealth = result.points[-1].real_wealth
            direct = START * prod(1 + month.returns[asset]
                                  for month in months[start:end + 1]) * base / final
            if wealth is None or not isclose(wealth, direct, rel_tol=1e-12):
                raise ValueError("Real wealth disagrees with direct compounding and deflation")
            values[asset].append(wealth)
            logs[asset].append(result.real_log_growth)

    eligible = count - len(excluded)
    if eligible < 2 or any(len(wealth) != eligible for wealth in values.values()):
        raise ValueError("Insufficient or inconsistent paired sample")
    summaries = {}
    for asset, wealth in values.items():
        cuts = quantiles(wealth, n=20, method="inclusive")
        summaries[asset] = dict(shortfalls=sum(value < START for value in wealth),
                                min=min(wealth), p05=cuts[0], median=cuts[9], p95=cuts[18],
                                max=max(wealth), ruin=wealth.count(0),
                                mean_log_growth="-Infinity" if -inf in logs[asset] else mean(logs[asset]))
    diff = 100 * (summaries["equity"]["shortfalls"] - summaries["bills"]["shortfalls"]) / eligible
    return dict(windows=count, eligible=eligible, exclusions=excluded, equity_minus_bills_pp=diff,
                real_terminal_wealth=summaries)


def downside(months, asset):
    result = simulate(months, Portfolio(START, {asset: 1}, {}))
    if result.max_drawdown == 0:
        return dict(drawdown=0, peak=None, trough=None, recovery=None, months=0)
    trough = max(result.points, key=lambda point: point.drawdown)
    episode = next(episode for episode in result.drawdowns
                   if (episode.peak_month is None or episode.peak_month < trough.month)
                   and (episode.recovery_month is None or trough.month < episode.recovery_month))
    return dict(drawdown=result.max_drawdown, peak=episode.peak_month, trough=trough.month,
                recovery=episode.recovery_month, months=episode.elapsed_months)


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
    if len(rows) != expected["rows"]:
        raise ValueError("Unexpected row count")
    months = [Month(row["month"], {"equity": float(row["market_return_usd"]),
                                  "bills": float(row["treasury_bill_return_usd"])},
                    float(row["cpi_end"]) if row["cpi_end"] else None) for row in rows]
    start_cpi = float(rows[0]["cpi_start"])
    eligible = sum((months[i - 1].cpi if i else start_cpi) is not None
                   and months[i + 119].cpi is not None for i in range(len(months) - 119))
    if (len(months) - 119, eligible) != (1084, 1083):
        raise ValueError("Unexpected registered primary window counts")
    split = next(i for i, month in enumerate(months) if month.date == "1976-01")
    full = {horizon: compare(months, start_cpi, horizon) for horizon in (12, 60, 120)}
    segments = {"through_1975": compare(months[:split], start_cpi, 120),
                "from_1976": compare(months[split:], months[split - 1].cpi, 120)}
    print(json.dumps(dict(input_sha256=fingerprint, full=full, split=segments,
                          nominal_downside={asset: downside(months, asset) for asset in ASSETS}),
                     indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
