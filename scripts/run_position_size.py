"""Exact path enumeration for the registered synthetic ACM-001-004 study."""
import json
from itertools import product
from math import exp, fsum, isclose, log1p

PATHS = tuple(product((False, True), repeat=10))


def evaluate(p, stake):
    f = stake / 100
    weights, floor, ruin, logs = [], [], [], []
    for path in PATHS:
        wins = sum(path)
        weight = p**wins * (1-p)**(10-wins)
        weights.append(weight)
        numerator = denominator = 1
        breached = False
        for win in path:
            numerator *= 100 + stake if win else 100 - stake
            denominator *= 100
            breached |= 5 * numerator < 4 * denominator
        if breached:
            floor.append(weight)
        if numerator == 0:
            ruin.append(weight)
        else:
            logs.append(weight * log1p((numerator - denominator) / denominator))
    if not isclose(fsum(weights), 1, abs_tol=1e-14):
        raise ArithmeticError("Path weights do not sum to one")
    ruin_probability = fsum(ruin)
    expected_log = None if ruin_probability else fsum(logs)
    if f == 1:
        if not isclose(ruin_probability, 1-p**10, abs_tol=1e-14):
            raise ArithmeticError("Ruin cross-check failed")
    elif not isclose(expected_log, 10 * (p*log1p(f) + (1-p)*log1p(-f)), abs_tol=1e-14):
        raise ArithmeticError("Log-growth cross-check failed")
    return dict(stake_pct=stake, expected_log=expected_log,
                equivalent_terminal_usd=0 if expected_log is None else 100*exp(expected_log),
                floor_probability=fsum(floor), ruin_probability=ruin_probability)


def run():
    output = []
    for p in (0.60, 0.55, 0.50, 0.45):
        grid = [evaluate(p, stake) for stake in (0, 5, 10, 15, 20, 25, 50, 100)]
        finite = [r for r in grid if r["expected_log"] is not None]
        key = lambda row: (row["expected_log"], -row["stake_pct"])
        output.append(dict(success_probability=p, grid=grid,
                           unconstrained=max(finite, key=key)["stake_pct"],
                           constrained=max((r for r in finite if r["floor_probability"] <= 0.10),
                                           key=key)["stake_pct"]))
    return output


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, allow_nan=False))
