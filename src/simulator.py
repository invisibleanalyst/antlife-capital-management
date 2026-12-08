"""Monthly long-only portfolio simulation with optional start-of-month trades."""

from dataclasses import dataclass
from math import fsum, inf, isclose, isfinite, log, log1p
import re

CASH = "cash"


@dataclass(frozen=True)
class Month:
    date: str
    returns: dict[str, float]
    cpi: float | None = None


@dataclass(frozen=True)
class Portfolio:
    initial_wealth: float
    initial_weights: dict[str, float]
    rebalances: dict[str, dict[str, float]]
    cost_rate: float = 0.0


@dataclass(frozen=True)
class Point:
    month: str
    wealth: float
    real_wealth: float | None
    cost: float
    turnover: float
    drawdown: float


@dataclass(frozen=True)
class Drawdown:
    peak_month: str | None
    recovery_month: str | None
    elapsed_months: int


@dataclass(frozen=True)
class Result:
    points: tuple[Point, ...]
    log_growth: float
    real_log_growth: float | None
    max_drawdown: float
    drawdowns: tuple[Drawdown, ...]


def _month_number(label):
    if not re.fullmatch(r"[0-9]{4}-(0[1-9]|1[0-2])", label):
        raise ValueError(f"Invalid month: {label}")
    return 12 * int(label[:4]) + int(label[5:])


def _weights(weights, assets):
    total = fsum(weights.values())
    if (set(weights) - assets or any(not isfinite(x) or x < 0 for x in weights.values())
            or not isclose(total, 1.0, rel_tol=0, abs_tol=1e-12)):
        raise ValueError("Weights must be finite, long-only, and sum to one across known assets")
    return {asset: weights.get(asset, 0.0) / total for asset in sorted(assets)}


def _validate_cpi(cpi):
    if cpi is not None and (not isfinite(cpi) or cpi <= 0):
        raise ValueError("CPI must be positive and finite when observed")


def _rebalance(holdings, target, cost_rate):
    wealth = fsum(holdings.values())
    if wealth == 0:
        return holdings, 0.0, 0.0
    current = {asset: value / wealth for asset, value in holdings.items()}

    def traded_fraction(remaining_fraction):
        return fsum(abs(remaining_fraction * target[asset] - weight)
                    for asset, weight in current.items() if asset != CASH)

    # Solve net wealth + trading cost = starting wealth on a unit scale.
    remaining = 1.0
    if cost_rate and traded_fraction(1.0):
        low, high = 0.0, 1.0
        for _ in range(53):
            mid = (low + high) / 2
            if mid + cost_rate * traded_fraction(mid) > 1.0:
                high = mid
            else:
                low = mid
        remaining = (low + high) / 2
    turnover = traded_fraction(remaining)
    return ({asset: wealth * remaining * weight for asset, weight in target.items()},
            wealth * cost_rate * turnover, turnover)


def _log_growth(final, initial):
    if final == 0:
        return -inf
    change = final - initial
    if abs(change) <= 0.5 * initial:
        return log1p(change / initial)
    return log(final) - log(initial)


def simulate(months, portfolio, *, starting_cpi=None):
    """Run a fresh path. Rebalances use target weights supplied before that month's returns."""
    months = tuple(months)
    if not months:
        raise ValueError("At least one month is required")
    initial = portfolio.initial_wealth
    if not isfinite(initial) or initial <= 0 or not 0 <= portfolio.cost_rate < 1:
        raise ValueError("Initial wealth must be positive and finite and cost rate in [0, 1)")
    _validate_cpi(starting_cpi)
    labels = [month.date for month in months]
    indices = [_month_number(label) for label in labels]
    if any(b - a != 1 for a, b in zip(indices, indices[1:])):
        raise ValueError("Months must be consecutive and increasing")
    if set(portfolio.rebalances) - set(labels):
        raise ValueError("Rebalance schedule contains dates outside the path")
    assets = set(months[0].returns)
    if not assets:
        raise ValueError("At least one asset return is required")
    weights = _weights(portfolio.initial_weights, assets)
    targets = {label: _weights(target, assets) for label, target in portfolio.rebalances.items()}
    holdings = {asset: initial * weight for asset, weight in weights.items()}
    points, drawdowns = [], []
    peak, peak_index, peak_month = initial, -1, None
    underwater = False

    for index, month in enumerate(months):
        if set(month.returns) != assets or any(
            not isfinite(value) or value < -1 for value in month.returns.values()
        ):
            raise ValueError(f"Missing or invalid asset return in {month.date}")
        _validate_cpi(month.cpi)
        cost = turnover = 0.0
        if month.date in targets:
            holdings, cost, turnover = _rebalance(holdings, targets[month.date], portfolio.cost_rate)
        holdings = {asset: value * (1.0 + month.returns[asset]) for asset, value in holdings.items()}
        wealth = fsum(holdings.values())
        if not isfinite(wealth):
            raise ValueError(f"Wealth overflow in {month.date}")
        if wealth >= peak or isclose(wealth, peak, rel_tol=2e-15):
            if underwater:
                drawdowns.append(Drawdown(peak_month, month.date, index - peak_index))
            peak, peak_index, peak_month = max(peak, wealth), index, month.date
            underwater = False
        else:
            underwater = True
        real = None
        if starting_cpi is not None and month.cpi is not None:
            real = wealth * (starting_cpi / month.cpi)
            if not isfinite(real) or (wealth > 0 and real == 0):
                raise ValueError(f"Real wealth outside numeric range in {month.date}")
        drawdown = 1 - wealth / peak if underwater else 0.0
        points.append(Point(month.date, wealth, real, cost, turnover, drawdown))

    if underwater:
        drawdowns.append(Drawdown(peak_month, None, len(points) - 1 - peak_index))
    last = points[-1]
    return Result(tuple(points), _log_growth(last.wealth, initial),
                  None if last.real_wealth is None else _log_growth(last.real_wealth, initial),
                  max(point.drawdown for point in points), tuple(drawdowns))


def rolling_simulations(months, portfolio, horizon, *, starting_cpi=None):
    """Restart the same initial policy at each window and use its own CPI base."""
    months = tuple(months)
    if not isinstance(horizon, int) or not 1 <= horizon <= len(months):
        raise ValueError("Horizon must be a positive integer within the supplied path")
    indices = [_month_number(month.date) for month in months]
    if any(b - a != 1 for a, b in zip(indices, indices[1:])):
        raise ValueError("Months must be consecutive and increasing")
    if set(portfolio.rebalances) - {month.date for month in months}:
        raise ValueError("Rebalance schedule contains dates outside the path")
    for start in range(len(months) - horizon + 1):
        window = months[start:start + horizon]
        schedule = {month.date: portfolio.rebalances[month.date] for month in window
                    if month.date in portfolio.rebalances}
        policy = Portfolio(portfolio.initial_wealth, portfolio.initial_weights, schedule, portfolio.cost_rate)
        base_cpi = months[start - 1].cpi if start else starting_cpi
        yield simulate(window, policy, starting_cpi=base_cpi)


def expected_log_growth(results, probabilities):
    """Probability-weighted log growth, including negative infinity on ruin."""
    pairs = tuple(zip(results, probabilities, strict=True))
    if (not pairs or any(not isfinite(p) or p < 0 for _, p in pairs)
            or not isclose(fsum(p for _, p in pairs), 1, rel_tol=0, abs_tol=1e-12)):
        raise ValueError("Supply one probability per result, summing to one")
    return fsum(result.log_growth * p for result, p in pairs if p > 0)
