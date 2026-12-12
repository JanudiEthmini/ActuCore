import unittest

from modules.premium import (
    calculate_pure_premium,
    calculate_risk_loading,
    calculate_gross_premium,
    calculate_expense_and_profit
)


class TestPremiumCalculator(unittest.TestCase):

    def test_pure_premium(self):

        frequency, severity, premium = (
            calculate_pure_premium(
                1000, 80, 4000000
            )
        )

        self.assertAlmostEqual(frequency, 0.08)
        self.assertAlmostEqual(severity, 50000)
        self.assertAlmostEqual(premium, 4000)


    def test_risk_loading(self):

        loading, adjusted_premium = (
            calculate_risk_loading(4000, 0.10)
        )

        self.assertAlmostEqual(loading, 400)
        self.assertAlmostEqual(adjusted_premium, 4400)


    def test_gross_premium(self):

        premium = calculate_gross_premium(
            4400, 0.15, 0.05
        )

        self.assertAlmostEqual(premium, 5500)


    def test_expense_and_profit(self):

        expense, profit = calculate_expense_and_profit(
            5500, 0.15, 0.05
        )

        self.assertAlmostEqual(expense, 825)
        self.assertAlmostEqual(profit, 275)


    def test_zero_claims(self):

        frequency, severity, premium = (
            calculate_pure_premium(1000, 0, 0)
        )

        self.assertEqual(frequency, 0)
        self.assertEqual(severity, 0)
        self.assertEqual(premium, 0)


    def test_invalid_loading_rates(self):

        with self.assertRaises(ValueError):

            calculate_gross_premium(
                4400, 0.60, 0.40
            )


if __name__ == "__main__":

    unittest.main()