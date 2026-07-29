import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from datetime import datetime

from airflow import DAG
from airflow.operators.python import PythonOperator

from src.main import main


with DAG(
    dag_id="weather_etl_pipeline",
    schedule=None,
    start_date=datetime(2026, 7, 29),
    catchup=False,
) as dag:

    run_pipeline = PythonOperator(
        task_id="run_pipeline",
        python_callable=main,
    )