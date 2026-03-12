from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

default_args = {
    "owner": "airflow"
}

with DAG(
    dag_id="stock_market_pipeline",
    default_args=default_args,
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False
) as dag:

    fetch_stock_data = BashOperator(
        task_id="fetch_stock_data",
        bash_command="python /opt/airflow/ingestion/fetch_stock_data.py"
    )

    upload_to_s3 = BashOperator(
        task_id="upload_to_s3",
        bash_command="python /opt/airflow/warehouse/upload_to_s3.py"
    )

    load_to_redshift = BashOperator(
        task_id="load_to_redshift",
        bash_command="echo 'Loading to Redshift step placeholder'"
    )

    fetch_stock_data >> upload_to_s3 >> load_to_redshift