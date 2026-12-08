"""Independent synthetic expectations derived from the simulator conventions."""

import math
import unittest
from fractions import Fraction

from src.simulator import Month, Portfolio, expected_log_growth, rolling_simulations, simulate


class SimulatorVerificationTests(unittest.TestCase):
    def test_drift_then_rebalance_before_the_next_return(self):
        months = [Month("2025-01", {"a": 0.2, "cash": 0}),
                  Month("2025-02", {"a": -0.1, "cash": 0.02})]
        initial = {"a": 0.5, "cash": 0.5}
        hold = simulate(months, Portfolio(100, initial, {}))
        trade = simulate(months, Portfolio(100, initial, {"2025-02": initial}))
        self.assertAlmostEqual(hold.points[-1].wealth, 60 * 0.9 + 50 * 1.02)
        self.assertAlmostEqual(trade.points[-1].wealth, 55 * (0.9 + 1.02))
        self.assertAlmostEqual(trade.points[-1].turnover, 5 / 110)

    def test_cost_of_selling_one_asset_and_buying_another(self):
        # Sell $100, buy x dollars, and pay 1% on both legs.
        # x + (100 + x)/100 = 100, so x = 9900/101.
        expected = Fraction(9900, 101)
        month = Month("2025-01", {"a": 0, "b": 0})
        policy = Portfolio(100, {"a": 1}, {month.date: {"b": 1}}, 0.01)
        point = simulate([month], policy).points[0]
        self.assertAlmostEqual(point.wealth, float(expected))
        self.assertAlmostEqual(point.cost, float(100 - expected))
        self.assertAlmostEqual(point.turnover, float((100 + expected) / 100))

    def test_rolling_windows_restart_and_use_their_own_cpi_base(self):
        months = [Month("2025-01", {"a": 0.1}, 110),
                  Month("2025-02", {"a": 0.2}, None),
                  Month("2025-03", {"a": -0.1}, 120)]
        policy = Portfolio(100, {"a": 1}, {})
        first, second = rolling_simulations(months, policy, 2, starting_cpi=100)
        self.assertAlmostEqual(first.points[-1].wealth, 132)
        self.assertIsNone(first.real_log_growth)
        self.assertAlmostEqual(second.points[-1].wealth, 108)
        self.assertAlmostEqual(second.points[-1].real_wealth, 99)
        self.assertAlmostEqual(second.real_log_growth, math.log(0.99))

    def test_weighted_log_growth_and_ruin(self):
        policy = Portfolio(100, {"a": 1}, {})
        loss, gain, ruin = [
            simulate([Month("2025-01", {"a": value})], policy)
            for value in (-0.2, 0.25, -1.0)
        ]
        self.assertAlmostEqual(expected_log_growth([loss, gain], [0.5, 0.5]), 0)
        self.assertAlmostEqual(expected_log_growth([gain, ruin], [1, 0]), math.log(1.25))
        self.assertEqual(expected_log_growth([gain, ruin], [0.99, 0.01]), -math.inf)

    def test_open_drawdown_measures_from_last_peak(self):
        months = [Month("2025-01", {"cash": 0.25}),
                  Month("2025-02", {"cash": -0.2}),
                  Month("2025-03", {"cash": 0.0})]
        result = simulate(months, Portfolio(100, {"cash": 1}, {}))
        (episode,) = result.drawdowns
        self.assertEqual((episode.peak_month, episode.recovery_month, episode.elapsed_months),
                         ("2025-01", None, 2))
        self.assertAlmostEqual(result.max_drawdown, 0.2)

    def test_invalid_returns_and_cpi_fail(self):
        policy = Portfolio(100, {"a": 1}, {})
        valid = Month("2025-01", {"a": 0})
        for invalid in (Month("2025-02", {}), Month("2025-02", {"a": -1.01}),
                        Month("2025-02", {"a": math.nan}), Month("2025-02", {"a": 0}, 0)):
            with self.subTest(month=invalid), self.assertRaises(ValueError):
                simulate([valid, invalid], policy)

    def test_flat_path_has_no_drawdown(self):
        result = simulate([Month("2025-01", {"a": 0, "cash": 0})],
                          Portfolio(100, {"a": 0.34, "cash": 1 - 0.34}, {}))
        self.assertEqual(result.drawdowns, ())
        self.assertEqual(result.max_drawdown, 0)

    def test_log_growth_preserves_small_wealth_changes(self):
        initial = 1e12
        result = simulate([Month("2025-01", {"a": math.ulp(1.0)})],
                          Portfolio(initial, {"a": 1}, {}))
        change = (result.points[-1].wealth - initial) / initial
        self.assertGreater(change, 0)
        self.assertTrue(math.isclose(result.log_growth, math.log1p(change), rel_tol=1e-15))
