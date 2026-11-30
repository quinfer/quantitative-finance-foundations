import unittest

from implementations.portfolio_returns import compound_wealth, equal_weight_period_returns


class PortfolioReturnsTest(unittest.TestCase):
    def test_quickstart_rebalanced_wealth(self):
        closes = [(100, 100), (110, 100), (99, 110)]
        period_returns = equal_weight_period_returns(closes)

        self.assertEqual(len(period_returns), 2)
        self.assertAlmostEqual(period_returns[0], 0.05)
        self.assertAlmostEqual(period_returns[1], 0.0)
        self.assertAlmostEqual(compound_wealth(100, period_returns), 105.0)

    def test_wealth_compounds_equal_and_opposite_returns(self):
        self.assertAlmostEqual(compound_wealth(100_000, [0.05, -0.05]), 99_750.0)

    def test_missing_asset_price_reports_inconsistent_closes(self):
        with self.assertRaisesRegex(ValueError, "same number of assets"):
            equal_weight_period_returns([(100, 100), (110,)])
