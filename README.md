# Olist E-Commerce Data Analysis (Python)

## Project Overview
This project is an end-to-end e-commerce data analysis using the Olist (Brazil) marketplace dataset.
It includes data cleaning, merging multiple datasets into a master dataset, and visualizing KPIs using Python.

## Tools Used
- Python
- Pandas
- Matplotlib

## Steps Performed
1. Loaded multiple CSV tables (customers, orders, items, payments, reviews, products)
2. Cleaned data (missing values, duplicates)
3. Created a master dataset by merging tables
4. Performed EDA
5. Built KPI charts using Matplotlib

## Files
- `main.py` → Main runner / base file
- `build_master.py` → Builds master dataset
- `eda_master.py` → Exploratory Data Analysis
- `dashboard_matplotlib.py` → KPI charts using Matplotlib

## Key KPIs Visualized
- Revenue trend over time
- Top product categories by revenue
- Review score distribution
- Payment type distribution
- Delivery delay distribution

## How to Run
```bash
pip install pandas matplotlib
python build_master.py
python dashboard_matplotlib.py
