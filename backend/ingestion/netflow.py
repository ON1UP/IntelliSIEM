# backend/ingestion/netflow.py

import json
from backend.ingestion.base import BaseIngestor


class NetflowIngestor(BaseIngestor):

    def __init__(self):
        super().__init__(source="netflow")

    def parse(self, raw_log: str) -> dict:
        try:
            flow = json.loads(raw_log)
        except json.JSONDecodeError:
            raise ValueError("Invalid NetFlow JSON record")

        return {
            "timestamp": flow.get("timestamp"),
            "host": flow.get("src_ip"),
            "src_ip": flow.get("src_ip"),
            "dst_ip": flow.get("dst_ip"),
            "src_port": flow.get("src_port"),
            "dst_port": flow.get("dst_port"),
            "protocol": flow.get("protocol"),
            "bytes": flow.get("bytes"),
            "source": "netflow"
        }
