# Product Profit Analyzer

I created this project as a hands-on way to learn Python. I worked through it step by step and asked for help when I got stuck. Along the way, I practiced reading CSV files, validating input, calculating metrics, and writing tests.

The program reads product data from a CSV file and calculates revenue, variable costs, and contribution margin for each product.

## Requirements

- Python 3
- No third-party packages are required

## Setup and usage

Clone the project branch and move into its folder:

```powershell
git clone --branch analyzer-test-version https://github.com/felixkerbel/product-profit-analyzer.git
Set-Location product-profit-analyzer
```

Run the program:

```powershell
python analyzer.py
```

## Input data

The program reads `products.csv`. It expects a header row with these columns:

```csv
product,units_sold,selling_price_per_unit,variable_cost_per_unit
Basic Widget,900,95,61
Premium Widget,300,120,75
Mini Widget,150,60,35
```

The sample products and values are fictional. Units sold must be a whole number. Prices and variable costs must be zero or greater.

## Example output

```text
Basic Widget revenue: €85500
Basic Widget variable cost: €54900
Basic Widget contribution margin: €30600
Premium Widget revenue: €36000
Premium Widget variable cost: €22500
Premium Widget contribution margin: €13500
Mini Widget revenue: €9000
Mini Widget variable cost: €5250
Mini Widget contribution margin: €3750
```

## Tests

Run the automated tests with:

```powershell
python -m unittest -v
```

The tests cover the calculations, zero units, required CSV columns, blank fields, invalid numbers, and negative values.

## Limitations

The program does not calculate operating profit because the input data does not include fixed costs. It expects the CSV columns shown above and reports an error when required columns or values are missing or invalid.
