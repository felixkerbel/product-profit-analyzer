import csv
from decimal import Decimal, InvalidOperation
import sys

def calculate_metrics(units_sold, selling_price_per_unit, variable_cost_per_unit):
    revenue = units_sold * selling_price_per_unit
    variable_cost = units_sold * variable_cost_per_unit
    contribution_margin = revenue - variable_cost
    return revenue, variable_cost, contribution_margin

REQUIRED_COLUMNS = {
    "product",
    "units_sold",
    "selling_price_per_unit",
    "variable_cost_per_unit"
}

def validate_columns(fieldnames):
    missing_columns = REQUIRED_COLUMNS - set(fieldnames or [])
    if missing_columns: raise ValueError(
        f"CSV is missing required columns : {', '.join(sorted(missing_columns))}"
    )

def parse_product_row(row, line_number):
    for column in REQUIRED_COLUMNS:
        if not row[column] or not row[column].strip():
            raise ValueError(
                f"CSV row {line_number}: '{column}' must not be blank"
            )

    try:
        units_sold = int(row["units_sold"])
        selling_price_per_unit = Decimal(row["selling_price_per_unit"])
        variable_cost_per_unit = Decimal(row["variable_cost_per_unit"])
    except (ValueError, InvalidOperation) as error:
        raise ValueError(
            f"CSV row {line_number}: units_sold, selling_price_per_unit "
            "and variable_cost_per_unit must contain valid numbers"
        ) from error

    if units_sold < 0:
        raise ValueError(
            f"CSV row {line_number}: 'units_sold' cannot be negative"
        )
    if selling_price_per_unit < 0:
        raise ValueError(
            f"CSV row {line_number}: 'selling_price_per_unit' cannot be negative"
        )   
    if variable_cost_per_unit < 0:
        raise ValueError(
            f"CSV row {line_number}: 'variable_cost_per_unit' cannot be negative"
        )   

    return units_sold, selling_price_per_unit, variable_cost_per_unit

def main():

    try:

        with open("products.csv", newline="", encoding="utf-8") as csv_file:
            
            reader = csv.DictReader(csv_file)

            validate_columns(reader.fieldnames)

            for row in reader:
                
                units_sold, selling_price_per_unit, variable_cost_per_unit = parse_product_row(
                    row, reader.line_num
                )

                revenue, variable_cost, contribution_margin = calculate_metrics(
                    units_sold,
                    selling_price_per_unit,
                    variable_cost_per_unit
                )
                
                print(f"{row['product']} revenue: €{revenue}")

                print(f"{row['product']} variable cost: €{variable_cost}")

                print(f"{row['product']} contribution margin: €{contribution_margin}")


    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()