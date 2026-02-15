from datetime import datetime
import os 
class BaseIngestor:
    def __init__(self, source:str):
        self.source= source
    def parse(self,raw_log:str):
        raise NotImplementedError("parse() must be implemented in child ingestor")
    def ingest(self,raw_log:str)->dict:
        parsed_log=self.parse(raw_log)
        return parsed_log
    def _is_valid(self,parsed_log:dict)->bool:
        required_fields = ["timestamp", "host", "message"]

        for field in required_fields:
            if field not in parsed_log:
                return False
        return True
    def _store_raw_log(self, raw_log: str):
        """
        Store raw log for forensic and reprocessing purposes.
        """
        base_dir = os.path.join("backend", "data", "raw_logs")
        os.makedirs(base_dir, exist_ok=True)

        filename = f"{self.source}_{datetime.utcnow().date()}.log"
        filepath = os.path.join(base_dir, filename)

        with open(filepath, "a", encoding="utf-8") as f:
            f.write(raw_log.strip() + "\n")
            