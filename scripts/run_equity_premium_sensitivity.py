"""Run the registered REP-001 historical sensitivity comparisons."""
import argparse
import json
from math import isclose
from pathlib import Path
from statistics import mean

from reproduce_equity_premium import ARCHIVE_HASH, load_real_returns


def run(archive):
    iso, years, real = load_real_returns(archive)
    baseline = real.notna().all(axis=1)
    post = baseline & years.ge(1950)
    if (int(baseline.sum()), int(post.sum())) != (1767, 1022):
        raise ValueError("Baseline counts did not reconcile")

    def summarize(mask):
        stocks = real.loc[mask, "eq_tr"]
        bills = real.loc[mask, "bill_rate"]
        premium = 100 * mean(stocks - bills)
        if not isclose(premium, 100 * (mean(stocks) - mean(bills)), abs_tol=1e-10, rel_tol=0):
            raise ArithmeticError("Paired premium failed reconciliation")
        return {"country_years": len(stocks), "premium_pp": premium}

    countries = sorted(iso.unique())
    by_country = {code: summarize(baseline & iso.eq(code)) for code in countries}
    omit = {code: summarize(baseline & iso.ne(code)) for code in countries}
    groups = {
        "baseline": summarize(baseline),
        "us_only": by_country["USA"],
        "exclude_us": omit["USA"],
        "equal_country_weights": {"country_years": int(baseline.sum()),
                                  "countries": len(countries),
                                  "premium_pp": mean(v["premium_pp"] for v in by_country.values())},
        "pre_1950": summarize(baseline & years.lt(1950)),
        "1950_onward": summarize(post),
        "omit_war_years": summarize(baseline & ~years.between(1914, 1919) & ~years.between(1939, 1947)),
        "stocks_bills_only": summarize(real[["eq_tr", "bill_rate"]].notna().all(axis=1)),
    }
    reference = groups["baseline"]["premium_pp"]
    if f"{reference:.2f}" != "5.85" or f"{groups['1950_onward']['premium_pp']:.2f}" != "7.42":
        raise ValueError("Baseline published values did not reconcile")
    fees = {f"{fee:.2f}": reference - fee for fee in (0.25, 0.50, 1.00)}
    for summary in [*groups.values(), *by_country.values(), *omit.values()]:
        summary["change_vs_baseline_pp"] = summary["premium_pp"] - reference
    positive = all(v["premium_pp"] > 0 for v in [*groups.values(), *omit.values()])
    return {"archive_sha256": ARCHIVE_HASH, "groups": groups, "by_country": by_country,
            "leave_one_out": omit, "fee_stress_pp": fees, "fee_break_even_pp": reference,
            "positive_in_all_aggregate_checks": positive and all(v > 0 for v in fees.values())}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    print(json.dumps(run(args.archive), indent=2, allow_nan=False))
