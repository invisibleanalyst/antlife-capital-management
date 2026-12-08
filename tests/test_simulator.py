import math
import unittest

from src.simulator import Month, Portfolio, expected_log_growth, rolling_simulations, simulate


class SimulatorSmokeTests(unittest.TestCase):
    def test_compounding_and_recovery_with_cpi_gap(self):
        months = [Month("2025-10", {"market": -0.2}, None),
                  Month("2025-11", {"market": 0.25}, 105)]
        policy = Portfolio(100, {"market": 1}, {})
        result = simulate(months, policy, starting_cpi=100)
        self.assertEqual([point.wealth for point in result.points], [80, 100])
        self.assertAlmostEqual(result.max_drawdown, 0.2)
        self.assertEqual(result.drawdowns[0].elapsed_months, 2)
        self.assertEqual(result.drawdowns[0].recovery_month, "2025-11")
        self.assertIsNone(result.points[0].real_wealth)
        self.assertAlmostEqual(result.points[1].real_wealth, 100 / 1.05)
        rolling = tuple(rolling_simulations(months, policy, 1, starting_cpi=100))
        self.assertTrue(all(result.real_log_growth is None for result in rolling))

    def test_cash_to_equity_trade_charges_cost_before_return(self):
        month = Month("2025-01", {"cash": 0, "market": 0.1})
        policy = Portfolio(101, {"cash": 1}, {month.date: {"market": 1}}, 0.01)
        point = simulate([month], policy).points[0]
        self.assertAlmostEqual(point.cost, 1)
        self.assertAlmostEqual(point.wealth, 110)

    def test_bankruptcy_is_absorbing(self):
        months = [Month("2025-01", {"market": -1}), Month("2025-02", {"market": 0.5})]
        result = simulate(months, Portfolio(100, {"market": 1}, {}))
        self.assertEqual(result.log_growth, -math.inf)
        self.assertEqual(result.max_drawdown, 1)
        self.assertIsNone(result.drawdowns[0].recovery_month)
        self.assertEqual(expected_log_growth([result], [1]), -math.inf)

    def test_missing_month_is_rejected(self):
        months = [Month("2025-01", {"cash": 0}), Month("2025-03", {"cash": 0})]
        with self.assertRaisesRegex(ValueError, "consecutive"):
            simulate(months, Portfolio(100, {"cash": 1}, {}))
