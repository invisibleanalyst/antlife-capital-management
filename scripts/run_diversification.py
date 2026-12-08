"""Run the registered ACM-001-005 comparison."""
import argparse
import csv
import io
import json
from hashlib import sha256
from math import isclose, log
from pathlib import Path
from statistics import correlation, mean, median

from scripts.run_nominal_compounding import MANIFEST
from src.simulator import Month, Portfolio, simulate

POLICIES = {
    "stocks": (1, 0, 0), "bills": (0, 0, 0), "60_hold": (.6, 0, 0),
    **{f"{weight}_{name}_{fee}": (weight / 100, interval, fee / 1000)
       for weight, name, interval in ((40, "annual", 12), (60, "annual", 12),
                                      (80, "annual", 12), (60, "monthly", 1))
       for fee in (0, 1)},
}
PRIMARY = "60_annual_1"


def summary(results):
    return dict(median_wealth=median(r.points[-1].wealth for r in results),
                mean_log=mean(r.log_growth for r in results),
                mean_fees=mean(sum(p.cost for p in r.points) for r in results),
                median_drawdown=median(r.max_drawdown for r in results),
                worst_drawdown=max(r.max_drawdown for r in results))


def gradual(window):
    tranche = 100 / 12
    stock, peak, drawdown = 0, 100, 0
    for index, month in enumerate(window):
        if index < 12:
            stock += tranche
        stock *= 1 + month.returns["equity"]
        wealth = stock + max(0, 12 - index - 1) * tranche
        peak = max(peak, wealth)
        drawdown = max(drawdown, 1 - wealth / peak)
    return wealth, log(wealth / 100), drawdown


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("monthly_csv", type=Path)
    args = parser.parse_args()
    raw = args.monthly_csv.read_bytes()
    fingerprint = sha256(raw).hexdigest()
    expected = json.loads(MANIFEST.read_text())["output"]
    if fingerprint != expected["sha256"]:
        raise ValueError("Input differs from the registered snapshot")
    rows = list(csv.DictReader(io.StringIO(raw.decode())))
    months = [Month(r["month"], {"equity": float(r["market_return_usd"]),
                                "bills": float(r["treasury_bill_return_usd"])}) for r in rows]
    if len(months) != 1203:
        raise ValueError("Unexpected window counts")
    results = {name: [] for name in POLICIES}
    groups = {name: {policy: [] for policy in (PRIMARY, "stocks", "bills")}
              for name in ("under_3pct", "at_least_3pct")}
    timing = []
    for start in range(len(months) - 119):
        window = months[start:start + 120]
        for name, (equity, interval, fee) in POLICIES.items():
            weights = {"equity": equity, "bills": 1 - equity}
            schedule = {m.date: weights for m in window[interval::interval]} if interval else {}
            results[name].append(simulate(window, Portfolio(100, weights, schedule, fee)))
        stock, bill = (results[name][-1].points[-1].wealth for name in ("stocks", "bills"))
        hold = results["60_hold"][-1].points[-1].wealth
        if not isclose(hold, .6*stock + .4*bill, rel_tol=1e-12):
            raise ValueError("Buy-and-hold decomposition failed")
        timing.append(gradual(window))
        base, end = rows[start]["cpi_start"], rows[start + 119]["cpi_end"]
        if base and end:
            inflation_factor = float(end) / float(base)
            group = "at_least_3pct" if inflation_factor >= 1.03**10 else "under_3pct"
            for name in groups[group]:
                groups[group][name].append(results[name][-1].points[-1].wealth / inflation_factor)
    counts = {name: len(group["stocks"]) for name, group in groups.items()}
    if sum(counts.values()) != 1083:
        raise ValueError("Unexpected eligible real window count")

    def corr(series):
        return correlation([m.returns["equity"] for m in series], [m.returns["bills"] for m in series])

    stocks = results["stocks"]
    print(json.dumps(dict(input_sha256=fingerprint, windows=len(stocks),
              primary_drawdown_wins=sum(a.max_drawdown < b.max_drawdown
                                       for a, b in zip(results[PRIMARY], stocks, strict=True)),
              policies={name: summary(r) for name, r in results.items()},
              inflation_counts=counts,
              inflation={name: {k: dict(median_real=median(v), shortfalls=sum(x < 100 for x in v))
                                for k, v in group.items()} for name, group in groups.items()},
              correlations=dict(full=corr(months),
                                through_1975=corr([m for m in months if m.date <= "1975-12"]),
                                from_1976=corr([m for m in months if m.date >= "1976-01"])),
              gradual=dict(median_wealth=median(x[0] for x in timing),
                           mean_log=mean(x[1] for x in timing),
                           median_drawdown=median(x[2] for x in timing),
                           wins=sum(x[0] > r.points[-1].wealth for x, r in zip(timing, stocks, strict=True)))),
              indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
