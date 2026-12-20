
import json
from datetime import datetime
from pathlib import Path

slack_data = [
    {
        "developer_id": "DEV001",
        "event_type": "message",
        "channel": "development",
        "timestamp": datetime.now().isoformat()
    },
    {
        "developer_id": "DEV002",
        "event_type": "notification",
        "channel": "general",
        "timestamp": datetime.now().isoformat()
    }
]

output_file = Path(__file__).parent / "slack_events.json"

with open(output_file, "w") as file:
    json.dump(slack_data, file, indent=4)

print("Slack mock API data extracted successfully!")
