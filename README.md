# Product Profit Analyzer

A beginner Python project for analyzing fictional product sales and costs from CSV data.

> **Status:** Project setup is complete. The analysis code, sample CSV, and tests are the next steps. This status will be updated as the project develops.

## What this project will do

Build a command-line tool that reads a CSV file and calculates revenue, variable costs, contribution margin, and operating profit for each product. It will validate input data and report errors clearly.

## Step-by-step: what to do next

### 1. Set up your local working copy

Open VS Code, choose **Terminal → New Terminal**, and run:

```powershell
Set-Location 'C:\chat gpt felix\Studium'
git clone https://github.com/felixkerbel/product-profit-analyzer.git
Set-Location .\product-profit-analyzer
Copy-Item 'C:\chat gpt felix\Studium\Product Profit Analyzer - Lernstart\analyzer.py' .\analyzer.py
git status
```

You should see `analyzer.py` as an untracked file. Open this folder in VS Code with **File → Open Folder**. Write and save your own code in this copy.

### 2. Make the first calculation

Before coding, calculate Product A by hand:

| Input | Value |
| --- | ---: |
| Units sold | 900 |
| Selling price per unit | €95 |
| Variable cost per unit | €61 |

Expected results: revenue **€85,500**, variable costs **€54,900**, and contribution margin **€30,600**.

In `analyzer.py`, create variables for the inputs, calculate those three results, and print each result with a clear label. Run it:

```powershell
python analyzer.py
```

Compare your output with the expected results above. If Python is not found, install Python from its official website and reopen the terminal.

### 3. Save your first working version

Inspect what will be committed, then save and publish your own code:

```powershell
git status
git add analyzer.py
git diff --staged
git commit -m "Calculate revenue and contribution margin"
git push
```

A commit is a named snapshot of your work. The commit message says what changed. After `git push`, open this repository on GitHub and confirm the file and commit appear.

### 4. Build the project in small milestones

Do one milestone at a time. Run your program, check the result, then commit that change.

1. Add a fictional `products.csv` with a header and a few product rows.
2. Read the CSV in Python and display its rows.
3. Calculate revenue, variable costs, and contribution margin for every row.
4. Put related calculations into clearly named functions.
5. Validate missing, non-numeric, zero, and negative values. Show useful error messages.
6. Calculate operating profit when the required fixed-cost input is defined and explained.
7. Add automated tests for normal and invalid inputs.
8. Update this README with the real run command, a small fictional example, and the features that now work.

For each milestone, use `git status`, `git add <files>`, `git diff --staged`, `git commit -m "Describe the change"`, and `git push`. Never commit until you have reviewed the staged changes.

## Example calculation

For 900 units sold at €95 each, with variable costs of €61 per unit:

| Metric | Calculation | Result |
| --- | --- | ---: |
| Revenue | 900 × €95 | €85,500 |
| Variable costs | 900 × €61 | €54,900 |
| Contribution margin | €85,500 − €54,900 | €30,600 |

These figures are an example for learning, not real company data.

## What will be public

This repository is public. Anyone can view and download its tracked files and see its commit history. The finished project can include your Python source code, fictional sample CSV, tests, and this README with setup, usage, example output, and known limitations. Your GitHub profile can then link recruiters to the work.

Do not publish passwords, access tokens, private notes, personal data, real customer or employer data, or files you do not have permission to share. Check `git status` and `git diff --staged` before every commit. Do not claim features work until you have implemented and checked them.

## Progress

- [x] Public repository and initial README created
- [ ] Clone the repository and add your starter `analyzer.py`
- [ ] Implement and check the first calculation
- [ ] Read a fictional CSV and calculate metrics
- [ ] Add validation and automated tests
- [ ] Document verified usage and final project limitations
