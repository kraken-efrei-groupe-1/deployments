from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-sample-notebook-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 1, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:d0506fa61264c55ae621e6c9a0150d37dc314112'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/kraken-efrei-groupe-1/kraken-sample-notebook:d0506fa61264c55ae621e6c9a0150d37dc314112',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
