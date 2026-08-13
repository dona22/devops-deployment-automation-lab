# DevOps Deployment & Automation Lab

Portfolio project demonstrating containerization, deployment automation, Kubernetes/OpenShift configuration, infrastructure automation, health checks, secrets/configuration management, and observability.

**Docker | Kubernetes | OpenShift | GitHub Actions | Python | Linux | Ansible | Prometheus | Grafana**

## Highlights
- Containerized a Python/FastAPI service with Docker and a non-root runtime.
- Created Docker Compose orchestration for API + Prometheus + Grafana.
- Added Kubernetes Deployment, Service, ConfigMap, Secret, liveness/readiness probes, and resource limits.
- Added an OpenShift Route for external service exposure.
- Implemented GitHub Actions CI for automated tests and Docker image validation.
- Added Ansible host preparation.
- Provisioned Prometheus scraping and a Grafana dashboard.
- Documented architecture and troubleshooting.

## Run locally
```bash
cp .env.example .env
docker compose up --build -d
```
Open:
- API: http://localhost:8000
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000 (admin/admin for this local lab)

Generate traffic:
```bash
for i in {1..20}; do curl -s http://localhost:8000/ >/dev/null; done
```

Stop:
```bash
docker compose down
```

## Tests
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q
```

## Kubernetes
Replace `REPLACE_WITH_GITHUB_USERNAME` in `k8s/deployment.yml`, then apply the manifests.

## OpenShift
Apply the Kubernetes resources and then `openshift/route.yml`.

## Ansible
```bash
ansible-playbook -i ansible/inventory.ini ansible/site.yml
```

## CV-ready bullets
- Built and containerized a Python backend service using Docker, with Kubernetes and OpenShift configurations for repeatable deployments.
- Implemented a CI pipeline using GitHub Actions to automate testing and container image builds.
- Configured health checks, environment variables, secrets, Prometheus/Grafana monitoring, and Ansible-based infrastructure preparation.

> The Kubernetes/OpenShift assets are deployable lab configurations; test them on an accessible cluster before claiming live production deployment experience.
