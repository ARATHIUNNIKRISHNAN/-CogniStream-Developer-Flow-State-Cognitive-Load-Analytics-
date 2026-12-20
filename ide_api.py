
import json
from datetime import datetime
from pathlib import Path

ide_data = [
    {
        "developer_id": "DEV001",
        "event_type": "coding_start",
        "application": "VS Code",
        "duration_minutes": 60,
        "timestamp": datetime.now().isoformat()
    },
    {
        "developer_id": "DEV002",
        "event_type": "coding_pause",
        "application": "VS Code",
        "duration_minutes": 15,
        "timestamp": datetime.now().isoformat()
    }
]

output_file = Path(__file__).parent / "ide_events.json"

with open(output_file, "w") as file:
    json.dump(ide_data, file, indent=4)

print("IDE mock API data extracted successfully!")
