# Sales Analytics Project (Excel · MySQL · Python)

A complete, ATS-friendly portfolio project that analyzes synthetic sales data to uncover product, customer,
regional, and monthly trends. Built to match entry-level Data Analyst roles (Excel, MySQL, Python).

## Folder Structure
```
Sales_Analytics_Project_YashSharma/
├── data/
│   └── Sales_Data.csv
├── src/
│   └── analysis.py
├── sql/
│   └── queries.sql
└── reports/        # generated after running analysis.py
    ├── sales_by_region.csv
    ├── top_products.csv
    ├── monthly_sales.csv
    ├── repeat_customers.csv
    ├── sales_by_region.png
    ├── top_products.png
    └── monthly_sales_trend.png
```

## How to Run (Python)
1. Install Python 3.9+
2. Create a virtual environment (recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   ```
3. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
4. Run analysis:
   ```bash
   python src/analysis.py
   ```
   Outputs CSV summaries and PNG charts into the `reports/` folder.

## How to Use with MySQL
1. Create table & import data (adjust file path as needed):
   - Enable LOCAL infile if required:
     ```sql
     SET GLOBAL local_infile = 1;
     ```
   - Then run `sql/queries.sql` in your MySQL client. Update the path in `LOAD DATA LOCAL INFILE` if necessary.

## What to Showcase on Resume
- Built a complete sales analytics pipeline using **Excel-like transformations (via Pandas)**, **MySQL SQL queries**, and **Matplotlib**.
- Delivered **automated reports** (CSV + charts) for stakeholders.
- Highlighted insights: top products, regional sales, monthly trends, and repeat customers.

## Requirements
See `requirements.txt`