# Product Profit Analyzer

A Python command-line application for analyzing product sales and costs from structured CSV data.

**Status:** In development. The repository currently contains this project specification and build guide. The analysis implementation, sample dataset, and automated tests are still to be added.

## Scope

The planned application will read product records and calculate revenue, variable costs, contribution margin, and operating profit. It will validate input data and report actionable errors.

Operating profit will only be reported when fixed costs are supplied and their treatment is documented.

## Build guide

Work through the milestones in order. Implement and verify each part yourself, then record it in Git.

### 1. Set up a local copy

In VS Code, open **Terminal → New Terminal** and run:

```powershell
git clone https://github.com/felixkerbel/product-profit-analyzer.git
Set-Location .\product-profit-analyzer
```

Open the cloned folder in VS Code with **File → Open Folder**. Create a file named `analyzer.py` in the project folder. Save your work there.

### 2. Implement the initial calculation

Start with these fictional inputs:

| Input | Value |
| --- | ---: |
| Units sold | 900 |
| Selling price per unit | €95 |
| Variable cost per unit | €61 |

Calculate and print revenue (**€85,500**), variable costs (**€54,900**), and contribution margin (**€30,600**). Keep each output clearly labeled. Run the program:

```powershell
python analyzer.py
```

Check each result against the values above before moving on.

### 3. Record your first implementation

Review the file changes before committing:

```powershell
git status
git add analyzer.py
git diff --staged
git commit -m "Calculate revenue and contribution margin"
git push
```

A commit is a named snapshot of your work. Use a short message that describes the change. After pushing, confirm that the file and commit appear on GitHub.

### 4. Add CSV input

Create a small `products.csv` using fictional data. Include a header row and several products. Update the program to read the rows and calculate the metrics for each product.

### 5. Structure and validate the calculations

As the program grows:

1. Put repeated calculations into clearly named functions.
2. Check for missing columns, blank values, non-numeric values, and invalid quantities or prices.
3. Display understandable error messages instead of an unexplained traceback.
4. Define the fixed-cost input before calculating operating profit.

### 6. Add automated tests

Test normal calculations and invalid inputs. Include cases such as zero units, empty fields, malformed numbers, and missing columns. Run the tests and fix failures before committing.

### 7. Keep this README accurate

When functionality is implemented and checked, update the status, setup instructions, usage command, example input and output, test command, and known limitations. Describe only behavior that exists in the code and that you have verified.

For each milestone, review and publish your own changes:

```powershell
git status
git add analyzer.py products.csv test_analyzer.py README.md
git diff --staged
git commit -m "Describe the verified change"
git push
```

Only stage files that actually changed. Review the staged diff before committing.

## Example calculation

For 900 units sold at €95 each, with variable costs of €61 per unit:

| Metric | Calculation | Result |
| --- | --- | ---: |
| Revenue | 900 × €95 | €85,500 |
| Variable costs | 900 × €61 | €54,900 |
| Contribution margin | €85,500 − €54,900 | €30,600 |

These figures are illustrative and do not represent real company data.

## Public project contents

This repository is public. Its files and commit history can be viewed and downloaded by anyone. The intended portfolio deliverables are the source code you implement, fictional sample data, automated tests, and accurate documentation with usage examples and limitations.

Do not commit passwords, access tokens, private notes, personal data, real customer or employer data, or files you do not have permission to publish. Review `git status` and `git diff --staged` before each commit. Keep claims in this README aligned with tested features.

## Progress

- [x] Public repository and project specification
- [ ] Create a local clone and implement the first calculation
- [ ] Read fictional product data from CSV
- [ ] Add reusable calculations and input validation
- [ ] Add and run automated tests
- [ ] Document verified usage and limitations
