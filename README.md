# 🚀 Signal Monitoring System

## 📌 Overview
This project is a real-time signal monitoring system that simulates events, processes them through a backend, stores them in databases, and visualizes them via a dashboard.

---

## 🧱 Architecture

Worker → Backend (FastAPI) → MongoDB + Redis + Postgres → Frontend (Streamlit)

## Architecture Diagram

[Frontend (Streamlit)]
        ↓
[Backend (FastAPI)]
        ↓
 ┌───────────────┬───────────────┐
 |               |               |
Redis         MongoDB       PostgreSQL
(Cache)       (Events)      (Relational)
        ↓
     Worker Service

---

## ⚙️ Tech Stack

- FastAPI (Backend)
- Streamlit (Frontend)
- MongoDB (Event storage)
- Redis (Caching)
- PostgreSQL (Structured data)
- Docker Compose (Orchestration)

---

## 🐳 Setup Instructions

### 1. Clone repo
git clone https://github.com/srishailkumar13/incident_management_system.git
### 2. Run project
docker-compose up --build

### 3. Access apps
- Frontend: http://localhost:8501
- Backend API: http://localhost:8000

---

## 🔁 Backpressure Handling

This system handles backpressure using:

- Redis caching layer (short TTL)
- Lightweight event ingestion
- Worker throttling (controlled event generation rate)

If backend slows down:
- Redis temporarily stores latest metrics
- Worker continues sending but avoids overload via retry logic

---

## 🧪 Failure Simulation

To simulate system failures:

python sample-data/simulate_failure.py

This script generates:
- RDBMS outage simulation
- High event burst (backpressure scenario)

---

## ✨ Bonus Features

- Real-time dashboard updates
- Multi-database architecture
- Containerized microservices
- Worker-based event ingestion

---

## 📂 Project Structure

backend/ frontend/ sample-data/ docs/

---

## 📌 Future Improvements

- Add Prometheus + Grafana
- Add retry queues (Kafka/RabbitMQ)
- Add alerting system