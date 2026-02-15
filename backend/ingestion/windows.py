import json
from backend.ingestion.base import BaseIngestor

class WindowsIngestor(BaseIngestor):
    def __init__(self):
        super().__init__(source="windows")
    def parse(self, raw_log: str) -> dict:
        try:
            event = json.loads(raw_log)
        except json.JSONDecodeError:
            raise ValueError("Invalid JSON Windows event log")

        return {
            "timestamp": event.get("TimeCreated"),
            "host": event.get("Computer"),
            "event_id": event.get("EventID"),
            "level": event.get("Level"),
            "message": event.get("Message"),
            "source": "windows"
        }
