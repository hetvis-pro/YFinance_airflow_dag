from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.utils import timezone

from YFinance_airflow_dag.yfinance_etl import run_crypto_etl

default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "start_date": timezone.datetime(2020, 11, 8),
    "email": ["airflow@example.com"],
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=1),
}

with DAG(
    dag_id="yfinance_dag",
    default_args=default_args,
    description="Our first DAG with ETL process!",
    schedule="@daily",
    catchup=False,
) as dag:

    run_etl = PythonOperator(
        task_id="complete_yfinance_etl",
        python_callable=run_crypto_etl,
    )


