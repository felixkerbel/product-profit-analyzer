# Product Profit Analyzer

A beginner Python project for analyzing product sales and costs from CSV data.

> **Project status:** Learning project setup. The analysis code and tests have not been implemented yet. This repository is a public work in progress.

## Goal

Build a command-line tool that reads product data and calculates:

- Revenue
- Variable costs
- Contribution margin
- Operating profit

The aim is to make the calculations clear, validate the input data, and present results in a useful format.

## Planned workflow

1. Load product rows from a CSV file.
2. Check that required values are present and valid.
3. Calculate the financial metrics for each product.
4. Summarize the results and handle invalid input clearly.
5. Add automated tests and document how to run the tool.

These are planned features. They will be added as the project is built.

## Example calculation

For 900 units sold at €95 each, with variable costs of €61 per unit:

| Metric | Calculation | Result |
| --- | --- | ---: |
| Revenue | 900 × €95 | €85,500 |
| Variable costs | 900 × €61 | €54,900 |
| Contribution margin | €85,500 − €54,900 | €30,600 |

## Learning goals

- Python variables, functions, conditionals, and exceptions
- Reading and validating CSV files
- Financial calculations and clear output
- Writing automated tests
- Using Git commits to document development progress

## Run

Instructions and usage examples will be added after the first working version is implemented.

## Project notes

This project is being built step by step as a learning exercise. The calculations, implementation, tests, and future documentation will be developed and committed as the project progresses.
