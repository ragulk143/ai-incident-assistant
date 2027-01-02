# AI Incident Assistant for DevOps

An AI-powered DevOps incident assistant that uses Retrieval-Augmented Generation (RAG) to troubleshoot infrastructure issues, detect application failures, retrieve relevant runbooks, and recommend recovery actions.

The system integrates FastAPI, FAISS, FastEmbed, Groq, Kubernetes, Prometheus, and Alertmanager.

**Key principle:** Automated recovery requires human approval. The application checks the runbook's `restart_helps` policy before allowing a deployment restart.

---

## Architecture

### Normal troubleshooting workflow

```text
Engineer
   |
   v
FastAPI RAG Application
   |
   v
FAISS Vector Search <---- Runbooks
   |
   v
Groq LLM
   |
   v
Troubleshooting Answer
RAG Application
      |
      | Metrics
      v
 Prometheus
      |
      | Alert
      v
 Alertmanager
      |
      v
 Incident Service
      |
      +---- Read Kubernetes Pod Logs
      |
      +---- Retrieve Relevant Runbook
      |
      +---- Generate Incident Report
      |
      v
 Human Reviews Incident
      |
      v
 Approval API
      |
      +---- restart_helps: yes --> Restart Deployment
      |
      +---- restart_helps: no  --> Reject Restart
Features
- RAG-based troubleshooting using 20 DevOps runbooks.
- Semantic search using FastEmbed and FAISS.
- Top-3 runbook retrieval.
- AI-generated troubleshooting answers using Groq.
- Evaluation using 50 symptom queries.
- Prometheus metrics and alerting.
- Alertmanager integration.
- Kubernetes incident investigation using pod logs.
- AI-generated incident reports.
- Human-approved deployment recovery.
- Runbook-based restart safety policy.
- Docker containerization.
- GitHub Actions CI/CD.
- GitHub Container Registry image publishing.
Technology Stack
Component	Technology
Language	Python 3.12
API	FastAPI
Embeddings	FastEmbed
Embedding Model	BAAI/bge-small-en-v1.5
Vector Database	FAISS
LLM	Groq
Containerization	Docker
Orchestration	Kubernetes
Local Cluster	k3d
Monitoring	Prometheus
Alerting	Alertmanager
CI/CD	GitHub Actions
Container Registry	GHCR
Project Structure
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
├── LICENSE
│
├── data/
│   └── runbooks/
│       ├── oom-killed.md
│       ├── crashloop-backoff.md
│       ├── bad-api-key.md
│       ├── corrupted-index.md
│       └── ... (20 runbooks)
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


How RAG Works
1. DevOps runbooks are stored as Markdown files.
2. Runbooks are divided into searchable chunks.
3. FastEmbed generates vector embeddings.
4. FAISS indexes the embeddings.
5. An engineer submits a troubleshooting question.
6. FAISS retrieves the three most relevant chunks.
7. Groq generates an answer using the retrieved runbook context.
8. The response identifies the runbook used.
The evaluation script tests retrieval using 50 symptom queries and checks whether the expected runbook appears in the top three results.
API Reference
Main RAG Application
Default port: 8000
Method	Endpoint	Description
GET	/	Application health/info
GET	/ask?q=...	Ask a troubleshooting question
GET	/metrics	Prometheus metrics
POST	/chaos/index	Simulate FAISS index failure
POST	/chaos/apikey	Simulate API key failure
POST	/chaos/reset	Reset simulated failures
Example:
curl "http://localhost:8000/ask?q=OOMKilled"


Incident Service
Default port: 8001 inside Kubernetes.
Method	Endpoint	Description
GET	/	Incident service health/info
POST	/alert	Receive Alertmanager notifications
GET	/incidents	List generated incidents
POST	/approve/{incident_id}	Approve or reject recovery
Approval requires the x-token HTTP header.

Example:
curl -X POST \
  -H "x-token: $APPROVAL_TOKEN" \
  http://localhost:8002/approve/INCIDENT_ID


Replace INCIDENT_ID with an actual incident ID.
Monitoring and Alerting
Prometheus scrapes metrics from the RAG application.

The configured alert rule is:
- alert: RAGErrorsDetected
  expr: rate(rag_errors_total[1m]) > 0
  for: 30s


When the alert fires:
1. Alertmanager sends a notification to the incident service.
2. The incident service investigates Kubernetes pod logs.
3. It retrieves the relevant runbook.
4. Groq generates an incident report.
5. The engineer reviews the recommendation.
Human-Approved Recovery
The incident service uses the runbook metadata:
restart_helps: yes


or:
restart_helps: no


The approval API checks this value in application code.
- yes: A valid approval can trigger a Kubernetes Deployment restart.
- no: The restart is refused, even if an approval request is submitted.
The LLM does not execute commands or independently authorize recovery.
Installation and Local Development
Prerequisites
- Python 3.12
- Git
- Docker (for container testing)
- A Groq API key
Clone the repository
git clone https://github.com/ragulk143/ai-incident-assistant.git
cd ai-incident-assistant


Create a virtual environment
python -m venv .venv
source .venv/bin/activate


Install dependencies
pip install -r requirements.txt


Configure environment variables
Create a .env file:
GROQ_API_KEY=your_groq_api_key


Never commit .env or expose API keys in screenshots.
Start the application
uvicorn app:app --host 0.0.0.0 --port 8000


Test it:
curl "http://localhost:8000/ask?q=OOMKilled"


Evaluation
Run the retrieval evaluation:
python eval.py


The evaluation dataset is eval.jsonl.

It contains 50 symptom queries and their expected runbook filenames.

The minimum required top-3 retrieval hit rate is 0.80.
Docker
Build the image:
docker build -t ai-incident-assistant:v1 .


Run the container:
docker run --env-file .env -p 8000:8000 ai-incident-assistant:v1


Test:
curl "http://localhost:8000/ask?q=OOMKilled"


Kubernetes Deployment
The project uses k3d for its local Kubernetes environment.

Create the Kubernetes secret before deploying:
kubectl create secret generic incident-assistant-secret \
  --from-env-file=.env


The incident service also requires an APPROVAL_TOKEN key in this secret. Configure both required keys securely before deployment.

Apply the Kubernetes configurations:
kubectl apply -f k8s/app.yaml
kubectl apply -f k8s/incident-rbac.yaml
kubectl apply -f k8s/incident-service.yaml
kubectl apply -f k8s/monitoring/


Check deployments and pods:
kubectl get deployments
kubectl get pods
kubectl get services


CI/CD Pipeline
GitHub Actions runs on pushes to the main branch.

Workflow:
Git Push
   |
   v
GitHub Actions
   |
   v
Install Dependencies
   |
   v
Run RAG Evaluation
   |
   v
Build Docker Image
   |
   v
Push Image to GHCR


Container images are published to:

ghcr.io/ragulk143/ai-incident-assistant

The workflow uses GITHUB_TOKEN for registry authentication.
Failure Simulation and Testing
Two chaos switches are available for controlled failure testing.
FAISS index failure
curl -X POST http://localhost:8000/chaos/index


This simulates an index failure.
API key failure
curl -X POST http://localhost:8000/chaos/apikey


This simulates an API key failure.
Reset
curl -X POST http://localhost:8000/chaos/reset


Recovery scenarios tested
Scenario	Expected behavior
Index failure	Incident identifies corrupted-index runbook
Index recovery	Approved restart triggers Deployment rollout
API key failure	Incident identifies bad-api-key runbook
API key recovery	Restart refused because runbook says restart_helps: no
Demo
Demo video: [Add demo video link here]
Screenshots
Add screenshots of:
- RAG troubleshooting response.
- Kubernetes pods and deployments.
- Prometheus alert firing.
- Generated incident report.
- Successful human-approved recovery.
- Restart refusal for the API key failure scenario.
- GitHub Actions successful workflow.
Security Considerations
- API keys are provided through environment variables and Kubernetes Secrets.
- Incident service uses Kubernetes RBAC with restricted permissions.
- Approval requests require an authentication token.
- Restart decisions are controlled by runbook metadata in code.
- The LLM does not execute shell commands.
- Chaos endpoints and internal services should not be exposed publicly.
Future Improvements
- Incident history persistence.
- Alert deduplication and improved notification handling.
- Grafana dashboards.
- Additional incident types and runbooks.
- More comprehensive automated testing.
- Cloud deployment using Terraform and Azure.
Author
Ragul K

AI & Data Science | B.Tech

GitHub: https://github.com/ragulk143

Built as a DevOps and AI engineering project to explore RAG-based troubleshooting, Kubernetes observability, and safe incident recovery.
