# Retail ETL Pipeline with Snowflake

This project implements an ETL (Extract, Transform, Load) pipeline for retail sales data using Python and Snowflake.

## Project Structure

```
retail-etl-snowflake/
├── data/
│   └── sales.csv        # Sample sales dataset
├── scripts/
│   ├── extract.py       # Data extraction script
│   ├── transform.py     # Data transformation script
│   └── load_snowflake.py # Data loading script for Snowflake
├── sql/
│   ├── schema.sql       # Database schema definitions
│   └── queries.sql      # Sample analytical queries
└── architecture.png     # System architecture diagram
```

## Setup

1. Install required Python packages:
```bash
pip install pandas snowflake-connector-python
```

2. Configure Snowflake credentials in load_snowflake.py

## Usage

Run the ETL pipeline:
```bash
python scripts/load_snowflake.py
```

## Architecture

See architecture.png for the system design diagram.