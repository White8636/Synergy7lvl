import unittest
from decimal import Decimal
from finance import Order, calculate

class CalculatorTests(unittest.TestCase):
    def test_discount_transport_partner_cashless(self):
        result = calculate(Order(services=Decimal("19000"), transport=Decimal("500"), discount=Decimal("1000"), cashless=True, partner_fraction=Decimal("0.5")))
        self.assertEqual(result, {"service_after_discount":"18000.00", "customer_total":"18500.00", "cashless_deduction":"1480.00", "partner_payment":"9000.00", "owner_before_expenses":"8020.00"})

    def test_cash_no_partner(self):
        r = calculate(Order(services=Decimal("1300")))
        self.assertEqual(r["customer_total"], "1300.00")
        self.assertEqual(r["cashless_deduction"], "0.00")

    def test_discount_invalid(self):
        with self.assertRaises(ValueError):
            calculate(Order(services=Decimal("100"), discount=Decimal("101")))

    def test_share_invalid(self):
        with self.assertRaises(ValueError):
            calculate(Order(services=Decimal("100"), partner_fraction=Decimal("1.1")))

    def test_transport_excluded_from_share(self):
        r = calculate(Order(services=Decimal("1000"), transport=Decimal("500"), partner_fraction=Decimal("0.5")))
        self.assertEqual(r["partner_payment"], "500.00")

if __name__ == "__main__":
    unittest.main()
