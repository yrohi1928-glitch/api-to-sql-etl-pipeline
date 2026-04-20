# 🚀 API to SQL ETL Pipeline

## 📌 Overview
This project demonstrates a complete ETL (Extract, Transform, Load) pipeline using Python.

It extracts data from a REST API, transforms and validates the data, and loads it into SQL Server.

---

## ⚙️ Features
- Extract data from API using `requests`
- Transform and clean data
- Validate records (skip invalid data)
- Load data into SQL Server using `pyodbc`
- Incremental loading (avoiding duplicates)
- Logging for monitoring and debugging

---

## 🛠️ Tech Stack
- Python
- SQL Server
- REST API
- PyODBC
- Requests

---

## ▶️ How to Run

1. Install dependencies:
   pip install -r requirements.txt
2. Run the pipeline:
   python api_etl.py

---

## 📊 Output
- Data is loaded into SQL Server table `users_api`
- Logs are stored in `etl_log.txt`

---

## 💡 Key Learnings
- Built end-to-end ETL pipeline
- Worked with real API data
- Implemented data validation and error handling
- Automated data loading process

---

## 🔗 GitHub Repository
https://github.com/yrohi1928-glitch/api-to-sql-etl-pipeline
