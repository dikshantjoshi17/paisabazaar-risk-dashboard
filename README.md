# Credit Risk Analytics — Paisabazaar-inspired demo
Independent educational project, not affiliated with Paisabazaar. Uses reproducible synthetic data, not real customer records or the tutorial dataset.

## Run locally
```bash
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python src/generate_demo.py
python src/clean.py
python src/analyze.py
```
Run from the project root. Notebooks provide the same analysis. For SQL, execute schema.sql in MySQL 8+, import the cleaned CSV, then run business_analysis.sql. See dashboard/POWER_BI_SETUP.md for Power BI.

## Preview
![Credit scores](images/credit_scores.png)
![Debt](images/debt.png)

## Findings
See reports/business_insights.md. Synthetic findings cannot be generalized to real customers. Debt_to_Income is debt stock divided by annual income, not monthly repayment DTI. Missing values are retained rather than invented.

## Publish
Create an empty GitHub repository named paisabazaar-risk-dashboard. Run git init, git add ., git commit -m "Initial analytics demo", git branch -M main, git remote add origin YOUR_REPOSITORY_URL, git push -u origin main.

## Ready-to-use dashboard
Open `dashboard/index.html` in a browser. It works offline and includes three pages, four filters, KPI cards and twelve charts. This is a browser dashboard, not a Power BI PBIX.

## SQL verification
`sql/credit_risk.sqlite` contains the cleaned data. All 16 analytical queries were executed in SQLite; CSV outputs and validation are in `reports/`. MySQL setup remains untested.
