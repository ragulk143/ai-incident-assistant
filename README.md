# AI Incident Assistant for DevOps

\<p align="center">
&#x20; \<strong>AI-powered incident investigation, RAG-based troubleshooting, and human-approved Kubernetes recovery.\</strong>
\</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.12-blue?logo=python](https://img.shields.io/badge/Python-3.12-blue?logo=python)" />   \<img src="[https://img.shields.io/badge/FastAPI-API-009688?logo=fastapi](https://img.shields.io/badge/FastAPI-API-009688?logo=fastapi)" />   \<img src="[https://img.shields.io/badge/Kubernetes-Orchestration-326CE5?logo=kubernetes](https://img.shields.io/badge/Kubernetes-Orchestration-326CE5?logo=kubernetes)" />   \<img src="[https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker](https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker)" />   \<img src="[https://img.shields.io/badge/Prometheus-Monitoring-E6522C?logo=prometheus](https://img.shields.io/badge/Prometheus-Monitoring-E6522C?logo=prometheus)" />   \<img src="[https://img.shields.io/badge/Groq-LLM-black](https://img.shields.io/badge/Groq-LLM-black)" /> \</p>

\<p align="center">   \<a href="[https://github.com/ragulk143/ai-incident-assistant](https://github.com/ragulk143/ai-incident-assistant)">Repository\</a> ·   \<a href="#architecture">Architecture\</a> ·   \<a href="#demo">Demo\</a> ·   \<a href="#setup">Setup\</a> \</p>

---

## Overview

AI Incident Assistant is an AI-powered DevOps troubleshooting and incident management system.

It helps engineers investigate application failures by retrieving relevant operational runbooks, analyzing Kubernetes logs, and generating incident reports.

When an incident requires recovery, the system waits for human approval before restarting the application deployment.

**The central idea:** AI helps investigate incidents, but recovery decisions are controlled by application code and runbook policies.

## Demo

\<!-- Replace this placeholder with the actual demo GIF -->

\<p align="center">
&#x20; \<img src="docs/assets/demo.gif" alt="AI Incident Assistant demo" width="850"/>
\</p>

\<p align="center">   \<em>Demo GIF: troubleshooting, incident detection, and human-approved recovery.\</em> \</p>

**Full demo video:** [Watch the project demonstration](YOUR_DEMO_VIDEO_LINK)

## Architecture

### 1. RAG-based troubleshooting

```text
Engineer
   |
   v
FastAPI Application
   |
   v
FAISS Vector Search <--- DevOps Runbooks
   |
   v
Groq LLM
   |
   v
Troubleshooting Answer
```

### 2. Incident detection and recovery

```text
Application Failure
       |
       v
   Prometheus
       |
       v
  Alertmanager
       |
       v
 Incident Service
       |
       +---- Read Kubernetes Logs
       |
       +---- Retrieve Relevant Runbook
       |
       +---- Generate Incident Report
       |
       v
  Human Approval
       |
       v
  Policy Validation
       |
       +---- restart_helps: yes --> Restart Deployment
       |
       +---- restart_helps: no  --> Reject Restart
```

## Key Features

- **RAG troubleshooting:** Retrieves relevant DevOps runbooks using semantic search.
- **20 operational runbooks:** Covers common Kubernetes and infrastructure failures.
- **Vector search:** Uses FastEmbed and FAISS with top-3 retrieval.
- **LLM-powered reports:** Uses Groq to generate troubleshooting answers and incident reports.
- **Evaluation pipeline:** Tests retrieval against 50 symptom queries.
- **Monitoring:** Exposes Prometheus metrics.
- **Alerting:** Alertmanager forwards detected failures to the incident service.
- **Log investigation:** Incident service reads Kubernetes pod logs.
- **Human approval:** Deployment recovery requires an authenticated approval request.
- **Policy-based safety:** Restart is refused when the matching runbook says it will not help.
- **CI/CD:** GitHub Actions evaluates the project before building and publishing the Docker image.

## Technology Stack

| Area               | Technology                       |
| ------------------ | -------------------------------- |
| Language           | Python 3.12                      |
| API                | FastAPI                          |
| Embeddings         | FastEmbed                        |
| Embedding model    | BAAI/bge-small-en-v1.5           |
| Vector search      | FAISS                            |
| LLM                | Groq                             |
| Containerization   | Docker                           |
| Orchestration      | Kubernetes / k3d                 |
| Monitoring         | Prometheus                       |
| Alerting           | Alertmanager                     |
| CI/CD              | GitHub Actions                   |
| Container registry | GitHub Container Registry (GHCR) |

## Project Structure

```text
ai-incident-assistant/
│
├── app.py
├── rag.py
├── incident.py
├── eval.py
├── eval.jsonl
├── create_runbooks.py
├── requirements.txt
├── Dockerfile
├── README.md
│
├── data/
│   └── runbooks/
│       └── 20 DevOps troubleshooting runbooks
│
├── k8s/
│   ├── app.yaml
│   ├── incident-rbac.yaml
│   ├── incident-service.yaml
│   └── monitoring/
│       ├── alert-rules.yaml
│       ├── alertmanager-config.yaml
│       ├── alertmanager.yaml
│       ├── prometheus-config.yaml
│       └── prometheus.yaml
│
└── .github/
    └── workflows/
        └── ci.yml
```

## How It Works

### RAG troubleshooting

1. Operational runbooks are stored as Markdown files.
2. Runbooks are divided into searchable chunks.
3. FastEmbed generates vector embeddings.
4. FAISS indexes the embeddings.
5. An engineer submits a troubleshooting question.
6. The system retrieves the three most relevant chunks.
7. Groq generates an answer using the retrieved context.
8. The answer identifies the runbook used.

### Automated incident investigation

1. An application failure increments the error metric.
2. Prometheus evaluates the configured alert rule.
3. Alertmanager sends an alert to the incident service.
4. The incident service reads recent Kubernetes pod logs.
5. Relevant runbook content is retrieved.
6. Groq generates an incident report.
7. The engineer reviews the report and recommended action.
8. A valid approval request triggers recovery only when the runbook permits it.

## Runbook-Based Recovery Policy

Each runbook contains a recovery policy:

```yaml
restart_helps: yes
```

or:

```yaml
restart_helps: no
```

The incident service checks this metadata in application code.

| Runbook policy | Approval result                                         |
| -------------- | ------------------------------------------------------- |
| `yes`          | Authenticated approval can trigger a Deployment restart |
| `no`           | Restart is refused                                      |

The LLM does not execute commands or independently authorize recovery.

## Evaluation

The project includes an evaluation dataset containing 50 troubleshooting queries.

Run:

```bash
python eval.py
```

The evaluation checks whether the expected runbook appears within the top three retrieved results.

**Target retrieval hit rate:** 0.80 or higher.

The evaluation runs before the Docker build-and-push steps in GitHub Actions.

## API Reference

### Main RAG API

Default port: `8000`

| Method | Endpoint        | Description                    |
| ------ | --------------- | ------------------------------ |
| GET    | `/`             | Application information        |
| GET    | `/ask?q=...`    | Ask a troubleshooting question |
| GET    | `/metrics`      | Prometheus metrics             |
| POST   | `/chaos/index`  | Simulate index failure         |
| POST   | `/chaos/apikey` | Simulate API key failure       |
| POST   | `/chaos/reset`  | Reset failure simulation       |

Example:

```bash
curl "http://localhost:8000/ask?q=OOMKilled"
```

### Incident API

Internal service port: `8001`

| Method | Endpoint                 | Description                        |
| ------ | ------------------------ | ---------------------------------- |
| GET    | `/`                      | Incident service information       |
| POST   | `/alert`                 | Receive Alertmanager notifications |
| GET    | `/incidents`             | List generated incidents           |
| POST   | `/approve/{incident_id}` | Request incident recovery approval |

Approval requests require the `x-token` header.

Example:

```bash
curl -X POST \
  -H "x-token: $APPROVAL_TOKEN" \
  http://localhost:8002/approve/INCIDENT_ID
```

Replace `INCIDENT_ID` with an actual incident ID.

## Monitoring and Alerting

Prometheus scrapes the RAG application's `/metrics` endpoint.

The configured alert rule:

```yaml
- alert: RAGErrorsDetected
  expr: rate(rag_errors_total[1m]) > 0
  for: 30s
```

When the alert fires, Alertmanager forwards it to the incident service.

## CI/CD Pipeline

GitHub Actions runs on every push to the `main` branch.

```text
       Git Push
          |
          v
    GitHub Actions
          |
          v
   Install Dependencies
          |
          v
     Run Evaluation
          |
          v
    Build Docker Image
          |
          v
      Push to GHCR
```

Published image:

```text
ghcr.io/ragulk143/ai-incident-assistant
```

The workflow uses GitHub's `GITHUB_TOKEN` for registry authentication.

## Failure Simulation and Recovery Tests

The project includes two controlled failure simulations.

**Index failure**

```bash
curl -X POST http://localhost:8000/chaos/index
```

**API key failure**

```bash
curl -X POST http://localhost:8000/chaos/apikey
```

**Reset simulation**

```bash
curl -X POST http://localhost:8000/chaos/reset
```

### Verified recovery scenarios

| Scenario               | Observed result                                     |
| ---------------------- | --------------------------------------------------- |
| Index failure          | Incident identified `corrupted-index.md`            |
| Index recovery         | Approved restart triggered Deployment rollout       |
| API key failure        | Incident identified `bad-api-key.md`                |
| API key recovery       | Restart refused because `restart_helps: no`         |
| Normal troubleshooting | `/ask?q=OOMKilled` returned HTTP 200 after recovery |

## Screenshots

\<!-- Add actual screenshots to docs/assets/ and update these paths -->

### RAG troubleshooting



### Kubernetes deployment



### Prometheus alert



### Incident report



### Human-approved recovery



### Recovery refusal



## Setup

### Prerequisites

- Python 3.12
- Git
- Docker (for container testing)
- Groq API key

### Clone the repository

```bash
git clone https://github.com/ragulk143/ai-incident-assistant.git
cd ai-incident-assistant
```

### Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure environment variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit API keys or approval tokens.

### Start the RAG application

```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

Test:

```bash
curl "http://localhost:8000/ask?q=OOMKilled"
```

### Docker

Build:

```bash
docker build -t ai-incident-assistant:v1 .
```

Run:

```bash
docker run --env-file .env -p 8000:8000 ai-incident-assistant:v1
```

### Kubernetes

The project uses k3d for local Kubernetes deployment.

Create the Kubernetes Secret with both required keys, `GROQ_API_KEY` and `APPROVAL_TOKEN`, using a secure local environment file.

```bash
kubectl create secret generic incident-assistant-secret \
  --from-env-file=.env
```

Apply the deployment configurations:

```bash
kubectl apply -f k8s/app.yaml
kubectl apply -f k8s/incident-rbac.yaml
kubectl apply -f k8s/incident-service.yaml
kubectl apply -f k8s/monitoring/
```

Check the deployment:

```bash
kubectl get deployments
kubectl get pods
kubectl get services
```

## Security

- API keys are supplied through environment variables and Kubernetes Secrets.
- The incident service uses restricted Kubernetes RBAC permissions.
- Approval requests require an authentication token.
- Restart decisions are enforced by application code.
- The LLM does not execute shell commands.
- Internal services and chaos endpoints should not be exposed publicly.

## Future Improvements

- Persistent incident history.
- Alert deduplication.
- Grafana dashboards.
- Expanded automated testing.
- Additional runbooks.
- Optional cloud deployment using Terraform and Azure.

## Author

**Ragul K**

B.Tech — Artificial Intelligence and Data Science

[GitHub Profile](https://github.com/ragulk143)

---

\<p align="center">   \<strong>AI-assisted investigation. Human-controlled recovery.\</strong> \</p>
