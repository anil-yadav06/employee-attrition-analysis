# Employee Attrition Analysis Project

## 📌 Description
This project focuses on cleaning and analyzing employee data to identify factors affecting attrition.

## 🛠 Tools Used
- Python (Pandas)
- SQL (MySQL)
- Excel

## ⚙️ Process
- Cleaned raw data using Python
- Removed duplicates and handled missing values
- Stored cleaned data in MySQL
- Performed analysis using SQL and Pandas
- Created visualizations using Excel

## Run locally

Use Python 3 and a local MySQL server. From the repository root:

1. Install the packages: `python -m pip install pandas mysql-connector-python openpyxl`.
2. Open a MySQL client as a database administrator and run `scripts/schema.sql` once to create the database and table. Use a separate local account with `INSERT` access to `employee_project.employees` to run the script.
3. Set `MYSQL_USER` and `MYSQL_PASSWORD` for that account in your current terminal. On PowerShell 7+:

   ```powershell
   $env:MYSQL_USER = 'your-local-mysql-user'
   $env:MYSQL_PASSWORD = Read-Host 'MySQL password' -MaskInput
   python scripts/clean.py
   Remove-Item Env:MYSQL_PASSWORD
   ```

   On Bash:

   ```bash
   export MYSQL_USER='your-local-mysql-user'
   read -r -s -p 'MySQL password: ' MYSQL_PASSWORD
   printf '\\n'
   export MYSQL_PASSWORD
   python scripts/clean.py
   unset MYSQL_PASSWORD
   ```

   The script defaults to `localhost` and `employee_project`; you can override these with `MYSQL_HOST` and `MYSQL_DATABASE`. Keep real credentials out of files and commits. The script inserts records into MySQL, so use a fresh table when repeating the workflow to avoid duplicate inserts.

## 📊 Key Insights
- Pune has highest attrition (~51%)
- Female employees leave more (~49.7%)
- Mid-level employees have highest attrition (~42%)

## 📁 Files
- [scripts/clean.py](scripts/clean.py) → data cleaning and MySQL loading script
- [scripts/schema.sql](scripts/schema.sql) → database structure
- [data/Employee.csv](data/Employee.csv) → input dataset
- [output/cleaned_data.xlsx](output/cleaned_data.xlsx) → cleaned dataset

## 🚀 Outcome
Identified key factors influencing employee attrition and improved data quality.