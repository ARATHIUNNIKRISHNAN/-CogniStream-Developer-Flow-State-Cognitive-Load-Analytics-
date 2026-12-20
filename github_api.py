
import json
from datetime import datetime
from pathlib import Path

github_data = [
    {
        "developer_id": "DEV001",
        "event_type": "commit",
        "repository": "CogniStream",
        "timestamp": datetime.now().isoformat()
    },
    {
        "developer_id": "DEV002",
        "event_type": "pull_request",
        "repository": "CogniStream",
        "timestamp": datetime.now().isoformat()
    }
]

output_file = Path(__file__).parent / "github_events.json"

with open(output_file, "w") as file:
    json.dump(github_data, file, indent=4)

print("GitHub mock API data extracted successfully!")
