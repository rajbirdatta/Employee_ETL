# Employee ETL Pipeline

## Overview
This project demonstrates a simple ETL (Extract, Transform, Load) pipeline using Python, Pandas, and MySQL.

The pipeline:
- Reads employee data from a CSV file
- Cleans the data
- Removes duplicates
- Removes missing values
- Standardizes text
- Loads the cleaned data into MySQL
- Runs SQL analysis

## Technologies Used
- Python
- Pandas
- MySQL
- SQL
- Git
- GitHub

## Project Structure

Employee_ETL/
│
├── data/
│   └── employees.csv
├── sql/
│   └── analysis.sql
├── etl.py
└── README.md

## How to Run

Install dependencies:

```bash
pip install pandas mysql-connector-python
```

Run:

```bash
python etl.py
```

## SQL Analysis

The project includes SQL queries such as:

- Total employees
- Employees by department
- Average salary
- Highest salary
- Lowest salary
- Employees earning above 60000

See `sql/analysis.sql`.

## What I Learned

- ETL concepts
- Data cleaning with Pandas
- Loading data into MySQL
- SQL analysis
- Git and GitHub

## Author

Rajbir Datta