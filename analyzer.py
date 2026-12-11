import csv
from decimal import Decimal

with open("products.csv", newline="", encoding="utf-8") as csv_file:
    reader = csv.DictReader(csv_file)
    for row in reader:
        units_sold = int(row["units_sold"])
       
        selling_price_per_unit = Decimal(row["selling_price_per_unit" ])
       
        variable_cost_per_unit = Decimal(row["variable_cost_per_unit"])
        revenue = units_sold * selling_price_per_unit
        
        print(f"{row['product']} revenue: €{revenue}")

        variable_cost = units_sold * variable_cost_per_unit
        print(f"{row['product']} variable cost: €{variable_cost}")

        contribution_margin = revenue - variable_cost
        print(f"{row['product']} contribution margin: €{contribution_margin}")
