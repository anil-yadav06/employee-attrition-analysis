# Employee Attrition Analysis Project

## 📌 Description
This project uses Python, MySQL and Excel to clean a practice dataset and compare the observed share of records flagged as left (`LeaveOrNot = 1`). These descriptive comparisons do not establish what causes attrition.

## 🛠 Tools Used
- Python (Pandas)
- SQL (MySQL)
- Excel

## ⚙️ Process
- Cleaned raw data using Python
- Removed duplicates and handled missing values
- Stored cleaned data in MySQL
- Calculated grouped rates in pandas and loaded the cleaned data into MySQL for further querying
- Created visualizations using Excel

## Run locally

Clone the repository, then open a terminal in its root folder. You’ll need Python 3 and a local MySQL server.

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

## Key findings

After the script's deduplication and validity filters, **1,088 of 2,765 records (39.35%)** were flagged as left. There is no employee ID in the source, so these are record counts rather than verified counts of distinct employees.

| City | Cleaned records | Flagged as left | Share |
| --- | ---: | ---: | ---: |
| Pune | 801 | 408 | 50.94% |
| Bangalore | 1,171 | 410 | 35.01% |
| New Delhi | 792 | 270 | 34.09% |

Mumbai is included in the overall total but omitted from the comparison because it has only one cleaned record. The script also groups records by gender and **years of experience in the current domain**, not by job seniority.

## 📁 Files
- [scripts/clean.py](scripts/clean.py) → data cleaning and MySQL loading script
- [scripts/schema.sql](scripts/schema.sql) → database structure
- [data/Employee.csv](data/Employee.csv) → input dataset
- [output/cleaned_data.xlsx](output/cleaned_data.xlsx) → cleaned dataset

## 🚀 Outcome
The output is a cleaned Excel workbook, a populated MySQL table, and descriptive attrition comparisons.