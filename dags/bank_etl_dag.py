from airflow import DAG
from airflow.operators.python_operator import PythonOperator
from datetime import datetime
from etl_bank_project import run_etl


default_args = {
    'owner': 'chaitanya',
    'start_date': datetime(2024, 1, 1),
}


dag = DAG(
    'bank_etl_basic',
    default_args=default_args,
    schedule_interval='@daily',
    catchup=False
)


run_job = PythonOperator(
    task_id='run_etl_script',
    python_callable=run_etl,
    dag=dag
)