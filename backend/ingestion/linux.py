

import re
from datetime import datetime
from backend.ingestion.base import BaseIngestor


class LinuxIngestor(BaseIngestor):
    

    SYSLOG_PATTERN = re.compile(
        r"^(?P<timestamp>\w{3}\s+\d{1,2}\s+\d{2}:\d{2}:\d{2})\s+"
        r"(?P<host>[\w\.-]+)\s+"
        r"(?P<process>[\w\-\/]+)(?:\[\d+\])?:\s+"
        r"(?P<message>.+)$"
    )

    def __init__(self):
        super().__init__(source="linux")

    def parse(self, raw_log: str) -> dict:
        match = self.SYSLOG_PATTERN.match(raw_log.strip())

        if not match:
            raise ValueError("Unrecognized syslog format")

        data = match.groupdict()

        current_year = datetime.utcnow().year
        parsed_time = datetime.strptime(
            f"{current_year} {data['timestamp']}",
            "%Y %b %d %H:%M:%S"
        )

        return {
            "timestamp": parsed_time.isoformat(),
            "host": data["host"],
            "process": data["process"],
            "message": data["message"],
            "source": "linux"
        }
