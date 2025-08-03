# Data Pipeline (Redis Queue)

**Goal:** Demonstrate an end‑to‑end asynchronous data pipeline you might build to connect haptics/AI sensors to downstream processing.

* **Producer** FastAPI service enqueues JSON items to Redis  
* **Consumer** worker pulls items off the list and prints/handles them  
* Dockerfiles for both, plus Redis deployment  
* K8s manifests to run everything with `kubectl apply -f k8s/`

## Local test with docker-compose

```bash
docker compose up --build
```

(Provide your own `docker-compose.yaml` if you like.)
