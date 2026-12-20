from datetime import datetime
from pathlib import Path
import sys

from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator

PROJECT_PATH = Path(__file__).resolve().parents[2]
PYTHON = sys.executable

with DAG(
    dag_id="cognistream_daily_extraction",
    start_date=datetime(2026, 12, 20),
    schedule="@daily",
    catchup=False,
    tags=["CogniStream"],
) as dag:

    github_extraction = BashOperator(
        task_id="github_extraction",
        bash_command=f'"{PYTHON}" "{PROJECT_PATH}/github_api.py"'
    )

    slack_extraction = BashOperator(
        task_id="slack_extraction",
        bash_command=f'"{PYTHON}" "{PROJECT_PATH}/slack_api.py"'
    )

    ide_extraction = BashOperator(
        task_id="ide_extraction",
        bash_command=f'"{PYTHON}" "{PROJECT_PATH}/ide_api.py"'
    )

    github_extraction >> slack_extraction >> ide_extraction
