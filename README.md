# Data Engineering Pipeline (CSV + JSON → SQLite)

## Overview
This project demonstrates an end-to-end data engineering pipeline that:
- Ingests CSV and JSON data
- Maps external schemas to an internal standard
- Cleans and transforms data
- Loads data into a SQLite database
- Runs analytical SQL queries on the pipeline output

## Tech Stack
- Python
- Pandas
- SQLite
- SQL (Window Functions)

## Pipeline Steps
1. Load raw data (CSV / JSON)
2. Schema mapping
3. Data cleaning
4. Business transformations
5. Idempotent database load
6. SQL-based analytics

## How to Run
```bash
python pipeline.py
python query_db.py
