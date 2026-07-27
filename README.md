# 🌦️ Weather ETL Pipeline

## Overview

This project is an ETL (Extract, Transform, Load) pipeline built with Python.

The pipeline extracts weather data from the Open-Meteo API, stores the raw JSON files locally and in Amazon S3, transforms the data using pandas, and finally loads the processed data into PostgreSQL while also exporting it as a CSV file.

The project was developed to practice Data Engineering concepts such as ETL pipelines, cloud storage, logging, and database integration.


## Architecture

```text
               Open-Meteo API
                      │
                      ▼
          Extract weather data
                      │
                      ▼
         Save raw JSON locally
                      │
                      ▼
          Upload raw data to S3
                      │
                      ▼
      Transform data with pandas
                      │
          ┌───────────┴───────────┐
          ▼                       ▼
     weather.csv             PostgreSQL
```

Raw weather data is stored in Amazon S3 to simulate a Data Lake layer before the transformation process.


## Technologies

- Python
- Requests
- Pandas
- PostgreSQL
- SQLAlchemy
- SQL
- Amazon S3
- Boto3
- Logging
- Git
- GitHub

Technology	                Purpose

Python	               Build the ETL pipeline
Requests	           Extract data from the API
Pandas	               Transform the data
Amazon S3	           Store raw weather data
PostgreSQL	           Store processed data
SQLAlchemy	           Load data into PostgreSQL
Boto3	               Upload files to Amazon S3


## Project Structure

weather-etl-pipeline/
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


## Installation

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/weather-etl-pipeline.git
cd weather-etl-pipeline
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Linux / macOS**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 4. Install the dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the environment variables

Create a `.env` file from `.env.example` and fill in your own values.

Example:

```bash
cp .env.example .env
```

Then edit the `.env` file with:

- Open-Meteo API URLs
- PostgreSQL configuration
- Amazon S3 bucket name

### 6. Run the pipeline

```bash
python src/main.py
```

## Configuration

The project uses environment variables stored in a `.env` file.

| Variable | Description |
|----------|-------------|
| URL_BARCELONA | Open-Meteo API URL for Barcelona |
| URL_MADRID | Open-Meteo API URL for Madrid |
| URL_PARIS | Open-Meteo API URL for Paris |
| URL_LONDRES | Open-Meteo API URL for London |
| URL_BERLIN | Open-Meteo API URL for Berlin |
| DB_HOST | PostgreSQL host |
| DB_PORT | PostgreSQL port |
| DB_NAME | PostgreSQL database name |
| DB_USER | PostgreSQL username |
| DB_PASSWORD | PostgreSQL password |
| S3_BUCKET | Amazon S3 bucket name |


## Running the Pipeline

Run the pipeline with:

```bash
python src/main.py
```

The pipeline performs the following steps:

1. Extract weather data from the Open-Meteo API.
2. Save the raw JSON files locally.
3. Upload the raw data to Amazon S3.
4. Transform the data using pandas.
5. Export the transformed data to CSV.
6. Load the processed data into PostgreSQL.
```

## Future Improvements

- Automate the pipeline with Apache Airflow.
- Containerize the project using Docker.
- Store processed data in Parquet format.
- Implement unit tests.
- Add CI/CD with GitHub Actions.
- Integrate additional AWS services such as Glue and Athena.