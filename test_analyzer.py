import unittest
from decimal import Decimal

from analyzer import calculate_metrics, validate_columns, parse_product_row


class CalculateMetricsTest(unittest.TestCase):
    
    def test_calculate_metrics_for_product(self):
        actual = calculate_metrics(900, Decimal("95"), Decimal("61"))
        expected = (Decimal("85500"), Decimal("54900"), Decimal("30600"))
        self.assertEqual(actual, expected)

    def test_zero_units_gives_zero_metrics(self):
        actual = calculate_metrics(0, Decimal("95"), Decimal("61"))
        expected = (Decimal("0"), Decimal("0"), Decimal("0"))
        self.assertEqual(actual, expected)

    def test_validate_columns_accepts_required_headers(self):
        validate_columns([
            "product",
            "units_sold",
            "selling_price_per_unit",
            "variable_cost_per_unit"
        ])

    def test_validate_columns_rejects_missing_header(self):
        with self.assertRaisesRegex(ValueError, "variable_cost_per_unit"):
            validate_columns([
                "product",
                "units_sold",
                "selling_price_per_unit"
            ])

    def test_parse_product_row_converts_values(self):
        row = {
            "product": "Basic Widget",
            "units_sold": "900",
            "selling_price_per_unit": "95",
            "variable_cost_per_unit": "61"
        }
        actual = parse_product_row(row, 2)
        expected = (900, Decimal("95"), Decimal("61"))
        self.assertEqual(actual, expected)

    def test_parse_product_row_rejects_blank_column(self):
        row = {
            "product": "Basic Widget",
            "units_sold": "",
            "selling_price_per_unit": "95",
            "variable_cost_per_unit": "61"
        }
        with self.assertRaisesRegex(ValueError, "'units_sold' must not be blank"):
            parse_product_row(row, 2)

    def test_parse_product_row_rejects_invalid_number(self):
        row = {
            "product": "Basic Widget",
            "units_sold": "nine",
            "selling_price_per_unit": "95",
            "variable_cost_per_unit": "61"
        }
        with self.assertRaisesRegex(ValueError, "row 2.*valid numbers"):
            parse_product_row(row, 2)

    def test_parse_product_row_rejects_negative_values(self):
        for column in (
            "units_sold",
            "selling_price_per_unit",
            "variable_cost_per_unit",
        ):
            with self.subTest(column=column):
                row = {
                    "product": "Basic Widget",
                    "units_sold": "900",
                    "selling_price_per_unit": "95",
                    "variable_cost_per_unit": "61"
                }
                row[column] = "-1"
                with self.assertRaisesRegex(ValueError, "cannot be negative"):
                    parse_product_row(row, 2)

if __name__ == "__main__":
    unittest.main()