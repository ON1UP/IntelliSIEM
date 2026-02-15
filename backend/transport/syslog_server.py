import socket
import signal
import sys

from backend.ingestion.linux import LinuxIngestor
from backend.normalisation.normaliser import Normaliser


class SyslogServer:
    def __init__(self, host: str = "0.0.0.0", port: int = 1514):
        self.host = host
        self.port = port
        self.running = True

        self.ingestor = LinuxIngestor()
        self.normaliser = Normaliser()

    def _handle_sigint(self, sig, frame):
        print("\n[!] Syslog server shutting down ...")
        self.running = False

    def start(self):
        signal.signal(signal.SIGINT, self._handle_sigint)

        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.bind((self.host, self.port))
        sock.settimeout(1.0)

        print(f"[+] IntelliSIEM Syslog Server listening on {self.host}:{self.port}")

        try:
            while self.running:
                try:
                    data, addr = sock.recvfrom(8192)
                except socket.timeout:
                    continue

                self.handle_message(data, addr)

        finally:
            sock.close()
            print("[+] Socket closed")
            sys.exit(0)

    def handle_message(self, data: bytes, addr):
        try:
            raw_log = data.decode("utf-8", errors="ignore").strip()

            parsed_log = self.ingestor.ingest(raw_log)
            normalised_event = self.normaliser.normalise(parsed_log)

            print(normalised_event)

        except Exception as e:
            print(f"[!] Error processing log from {addr}: {e}")


if __name__ == "__main__":
    server = SyslogServer(port=1514)
    server.start()
1