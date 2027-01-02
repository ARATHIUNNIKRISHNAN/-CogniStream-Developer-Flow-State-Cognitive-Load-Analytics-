from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import clickhouse_connect
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="CogniStream API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_clickhouse_client():
    return clickhouse_connect.get_client(
        host=os.getenv("CLICKHOUSE_HOST"),
        port=int(os.getenv("CLICKHOUSE_PORT", 8123)),
        username=os.getenv("CLICKHOUSE_USER"),
        password=os.getenv("CLICKHOUSE_PASSWORD"),
        database=os.getenv("CLICKHOUSE_DATABASE")
    )

@app.get("/")
def home():
    return {"message": "CogniStream API is running"}

@app.get("/analytics")
def get_analytics():
    with get_clickhouse_client() as client:
        result = client.query("""
            SELECT source, count() AS total
            FROM events_new
            GROUP BY source
        """)

    counts = {row[0]: row[1] for row in result.result_rows}

    return {
        "github_events": counts.get("GitHub", 0),
        "slack_events": counts.get("Slack", 0),
        "ide_events": counts.get("IDE", 0),
        "total_events": sum(counts.values())
    }

@app.get("/developer-activity")
def get_developer_activity():
    with get_clickhouse_client() as client:
        result = client.query("""
            SELECT developer_id, count() AS total_events
            FROM events_new
            GROUP BY developer_id
            ORDER BY total_events DESC
            LIMIT 10
        """)

    return [
        {
            "developer_id": row[0],
            "total_events": row[1]
        }
        for row in result.result_rows
    ]
