from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-demo-python-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:50ad88056635f79ced70fae8b07dc28a3c4aba50'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/kraken-efrei-groupe-1/kraken-demo-python:50ad88056635f79ced70fae8b07dc28a3c4aba50',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
