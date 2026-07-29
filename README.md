# 🌦️ Weather ETL Pipeline

## Overview

This project is an end-to-end ETL (Extract, Transform, Load) pipeline built with Python.

The pipeline extracts weather data from the Open-Meteo API, stores the raw JSON files locally and in Amazon S3, transforms the data using pandas, exports the processed data as a CSV file, and finally loads it into PostgreSQL.

The workflow is orchestrated with Apache Airflow, simulating a real-world Data Engineering pipeline.

This project was developed to practice Data Engineering concepts including:

- ETL pipelines
- Data transformation
- Cloud storage (Amazon S3)
- Relational databases (PostgreSQL)
- Workflow orchestration with Apache Airflow
- Logging
- Git & GitHub

---

# Architecture

```text
                    Apache Airflow
                           │
                           ▼
                  Weather ETL Pipeline
                           │
                           ▼
                 Open-Meteo Weather API
                           │
                           ▼
                  Extract Weather Data
                           │
                           ▼
                 Save Raw JSON Locally
                           │
                           ▼
                  Upload JSON to Amazon S3
                           │
                           ▼
              Transform Data with Pandas
                           │
               ┌───────────┴───────────┐
               ▼                       ▼
         Export CSV             Load into PostgreSQL
```

The raw weather data is stored in Amazon S3 to simulate a Data Lake layer before being transformed and loaded into PostgreSQL.

---

# Technologies

| Technology | Purpose |
|------------|---------|
| Python | Build the ETL pipeline |
| Requests | Extract data from the API |
| Pandas | Transform the data |
| PostgreSQL | Store processed weather data |
| SQLAlchemy | Connect Python with PostgreSQL |
| SQL | Query the database |
| Amazon S3 | Store raw JSON files |
| Boto3 | Upload files to S3 |
| Apache Airflow | Orchestrate the ETL workflow |
| Logging | Monitor pipeline execution |
| Git | Version control |
| GitHub | Host the project |

---

# Project Structure

```text
weather-etl-pipeline/
│
├── airflow/
│   ├── dags/
│   │   └── weather_dag.py
│   ├── logs/
│   ├── airflow.cfg
│   └── airflow.db
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── aws/
│   │   ├── __init__.py
│   │   └── s3.py
│   ├── config.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── logger.py
│   └── main.py
│
├── requirements.txt
├── README.md
├── .gitignore
└── .env.example
```

---

# Installation

## 1. Clone the repository

```bash
git clone https://github.com/<your-username>/weather-etl-pipeline.git

cd weather-etl-pipeline
```

---

## 2. Create a virtual environment

```bash
python -m venv .venv
```

---

## 3. Activate the virtual environment

### Linux / macOS

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

---

## 4. Install the dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Configure environment variables

Create a `.env` file from the provided example.

```bash
cp .env.example .env
```

Configure:

- Open-Meteo API URLs
- PostgreSQL credentials
- Amazon S3 bucket
- AWS credentials

---

# Environment Variables

| Variable | Description |
|----------|-------------|
| URL_BARCELONA | Weather API URL |
| URL_MADRID | Weather API URL |
| URL_PARIS | Weather API URL |
| URL_LONDON | Weather API URL |
| URL_BERLIN | Weather API URL |
| DB_HOST | PostgreSQL host |
| DB_PORT | PostgreSQL port |
| DB_NAME | Database name |
| DB_USER | Database user |
| DB_PASSWORD | Database password |
| S3_BUCKET | Amazon S3 bucket |

---

# Running the Pipeline

The project can be executed in two different ways.

## Option 1 — Run manually

```bash
python src/main.py
```

The pipeline will:

1. Extract weather data from the Open-Meteo API.
2. Save the raw JSON files locally.
3. Upload the raw files to Amazon S3.
4. Transform the data using pandas.
5. Export the processed data as CSV.
6. Load the processed data into PostgreSQL.

---

## Option 2 — Run with Apache Airflow

Initialize Airflow (first time only):

```bash
airflow db migrate
```

Start Airflow:

```bash
airflow standalone
```

Open your browser:

```
http://localhost:8080
```

Run the DAG:

```
weather_etl_pipeline
```

The DAG executes the complete ETL pipeline automatically.

---

# Output

After execution, the project generates:

- Raw JSON files
- Raw data stored in Amazon S3
- Processed CSV file
- PostgreSQL table containing the transformed weather data
- Airflow execution logs

---

# Future Improvements

- Split the Airflow DAG into multiple tasks (Extract, Transform and Load).
- Containerize the project with Docker and Docker Compose.
- Store processed data in Parquet format.
- Add automated unit tests.
- Implement CI/CD with GitHub Actions.
- Integrate AWS Glue for data processing.
- Load analytical data into Amazon Redshift.
- Monitor the pipeline with CloudWatch.

---

# Learning Objectives

This project was created to practice the following Data Engineering skills:

- Building ETL pipelines
- Working with REST APIs
- Data transformation using pandas
- Loading data into PostgreSQL
- Uploading data to Amazon S3
- Workflow orchestration with Apache Airflow
- Managing Python projects
- Using Git and GitHub for version control