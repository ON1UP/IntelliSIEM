class Normaliser:
    def normalise(self, parsed_log: dict) -> dict:
        source = parsed_log.get("source")

        if source == "linux":
            return self._normalise_linux(parsed_log)
        elif source == "windows":
            return self._normalise_windows(parsed_log)
        elif source == "netflow":
            return self._normalise_netflow(parsed_log)
        else:
            raise ValueError(f"Unsupported source type: {source}")

    def _normalise_linux(self, log: dict) -> dict:
        return {
            "event_time": log.get("timestamp"),
            "host": log.get("host"),
            "source_type": log.get("source"),
            "event_type": "syslog_event",
            "message": log.get("message"),
            "metadata": {
                "process": log.get("process")
            }
        }

    def _normalise_windows(self, log: dict) -> dict:
        event_id = log.get("event_id")
        event_type = "windows_event"

        if event_id == 4625:
            event_type = "login_failed"
        elif event_id == 4624:
            event_type = "login_success"

        return {
            "event_time": log.get("timestamp"),
            "host": log.get("host"),
            "source_type": log.get("source"),
            "event_type": event_type,
            "message": log.get("message"),
            "metadata": {
                "event_id": event_id,
                "level": log.get("level")
            }
        }


    def _normalise_netflow(self, log: dict) -> dict:
        return {
            "event_time": log.get("timestamp"),
            "host": log.get("host"),
            "source_type": log.get("source"),
            "event_type": "network_flow",
            "message": f"{log.get('src_ip')} -> {log.get('dst_ip')}",
            "metadata": {
                "src_ip": log.get("src_ip"),
                "dst_ip": log.get("dst_ip"),
                "src_port": log.get("src_port"),
                "dst_port": log.get("dst_port"),
                "protocol": log.get("protocol"),
                "bytes": log.get("bytes")
            }
        }
