# API to SQL ETL Pipeline

## Overview
This project extracts data from an API, transforms it, and loads it into SQL Server.

## Features
- API extraction using requests
- Data validation and transformation
- Upsert using MERGE (no duplicates)
- Logging
- Automation using Task Scheduler

## Tech Stack
- Python
- SQL Server
- pyodbc
- requests

## How to Run
1. Open terminal
2. Navigate to project folder
3. Run:
   python api_etl.py

## Output
- Data loaded into users_api table
- Logs stored in etl_log.txt