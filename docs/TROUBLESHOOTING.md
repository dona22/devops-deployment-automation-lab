# Troubleshooting

## Docker
`docker compose ps`
`docker compose logs api`
`curl -i http://localhost:8000/health/live`

## Kubernetes
`kubectl get pods -n devops-lab`
`kubectl describe pod <pod> -n devops-lab`
`kubectl logs <pod> -n devops-lab`

## OpenShift
`oc get route -n devops-lab`
`oc get svc -n devops-lab`
`oc logs deployment/devops-lab-api -n devops-lab`

## Prometheus
Open http://localhost:9090/targets and verify `api:8000` is UP.

## Grafana
Verify the provisioned Prometheus datasource and generate API traffic before expecting charts.
