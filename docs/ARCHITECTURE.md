# Architecture

```text
GitHub -> GitHub Actions (test/build) -> Docker image
                              |
                              +-> Docker Compose -> FastAPI -> Prometheus -> Grafana
                              +-> Kubernetes Deployment/Service
                              +-> OpenShift Route
Ansible -> repeatable host preparation
```

Reliability features: Docker health check, Kubernetes liveness/readiness probes, resource requests/limits.
Security features: non-root container, no privilege escalation, Linux capabilities dropped, ConfigMap/Secret separation.
