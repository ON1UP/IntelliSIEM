# IntelliSIEM

IntelliSIEM is a modular Security Information and Event Management (SIEM) system built in Python.  
It is designed with clear architectural separation between transport, ingestion, and normalisation layers, forming the foundation of a scalable security monitoring platform.

---

## 🚀 Current Architecture

IntelliSIEM currently implements the complete ingestion pipeline:

Syslog Server (UDP)  
  ↓  
Ingestors (Linux / Windows / NetFlow)  
  ↓  
Normaliser (Unified Event Schema)  
  ↓  
Detection Engine (Coming Next)

---

## ✅ Implemented Features

### 🔹 1. Transport Layer
- UDP-based Syslog Server
- Graceful shutdown handling
- Clean separation from business logic

### 🔹 2. Ingestion Layer
- Linux Syslog Ingestor
- Windows Event Ingestor
- NetFlow Ingestor
- Source-based raw log storage

### 🔹 3. Normalisation Layer
- Unified event schema
- Standardized event fields:
  - `event_time`
  - `host`
  - `source_type`
  - `event_type`
  - `message`
  - `metadata`

---

## 📂 Project Structure

IntelliSIEM/

├── agent/  
├── backend/  
│   ├── config/  
│   ├── data/  
│   │   ├── alerts/  
│   │   ├── normalized_logs/  
│   │   └── raw_logs/  
│   ├── detection/  
│   ├── ingestion/  
│   ├── normalisation/  
│   ├── response/  
│   ├── storage/  
│   ├── transport/  
│   └── utils/  
│  
├── frontend/  
├── scripts/  
└── tests/  

---

## 🧠 Design Principles

- Clear separation of concerns  
- Transport layer contains no parsing logic  
- Ingestors handle source-specific parsing  
- Normaliser converts logs into a unified schema  
- Detection engine will operate only on normalized events  

---

## 🛠 How to Run

### 1️⃣ Create Virtual Environment

```bash
python -m venv .venv
```

Activate (Windows):

```bash
.\.venv\Scripts\activate
```

---

### 2️⃣ Run Syslog Server

From project root:

```bash
python -m backend.transport.syslog_server
```

---

### 3️⃣ Send Test Log (Windows PowerShell)

```powershell
$udpClient = New-Object System.Net.Sockets.UdpClient
$data = [System.Text.Encoding]::UTF8.GetBytes("Jan 31 10:22:01 winhost sshd[111]: Test log")
$udpClient.Send($data, $data.Length, "127.0.0.1", 1514)
$udpClient.Close()
```

---

## 🎯 Roadmap

- Rule-based Detection Engine  
- Priority & Severity Scoring  
- Alert Generation  
- Event Correlation  
- REST API Layer  
- Frontend Dashboard  
- ML-based anomaly detection  

---

## 📌 Status

Milestone 1 Complete:  
✔ Transport Layer  
✔ Ingestion Layer  
✔ Normalisation Layer  

Next Milestone: Detection Engine  

---

## 📜 License

MIT License
