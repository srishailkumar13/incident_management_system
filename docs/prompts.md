# Prompts / Design Notes

## System Design
- Designed a distributed system using FastAPI + Redis + MongoDB + PostgreSQL
- Used Docker Compose to orchestrate services

## Backend
- Built REST APIs for ingestion and metrics
- Added worker service for async processing

## Data Layer
- PostgreSQL for relational storage
- MongoDB for event storage
- Redis for caching

## Issues Faced
- Docker networking issue (localhost vs service name)
- Fixed using service names (backend, mongodb, redis)

## Backpressure Handling
- Introduced worker-based processing
- Used Redis caching to reduce load
- Added retry handling for failed requests

## Failure Simulation
- Created sample_failure.py to simulate system outages