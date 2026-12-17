# Kubernetes Application Reliability & Observability Platform

A hands-on Site Reliability Engineering (SRE) project demonstrating application deployment, monitoring, alerting, failure simulation, troubleshooting, and recovery on Kubernetes.

The platform runs a containerized Flask application and uses Prometheus, Grafana, and Alertmanager to monitor application health and reliability. Slack integration delivers real-time firing and resolved alert notifications.

## Project Objectives

- Deploy and operate a containerized application on Kubernetes.
- Implement application-level metrics and observability.
- Build monitoring dashboards using Prometheus and Grafana.
- Configure actionable alerts and Slack notifications.
- Simulate common application and infrastructure failure scenarios.
- Document troubleshooting and recovery procedures through SRE runbooks.

## Architecture

The platform consists of the following components:

| Component | Purpose |
|---|---|
| Flask Application | Sample application exposing health, latency simulation, error simulation, and metrics endpoints |
| Docker | Containerizes the application using a non-root runtime |
| Kubernetes | Manages workloads, replicas, services, probes, and persistent storage |
| Prometheus | Collects application metrics and evaluates alert rules |
| Grafana | Visualizes application health, request rates, latency, and HTTP errors |
| Alertmanager | Groups and routes alerts and handles resolved notifications |
| Slack | Receives real-time alert notifications |

See [Architecture Documentation](docs/architecture.md) for the detailed architecture diagram.

## Technology Stack

- **Containerization:** Docker
- **Orchestration:** Kubernetes (k3s)
- **Application:** Python, Flask, Gunicorn
- **Monitoring:** Prometheus
- **Visualization:** Grafana
- **Alerting:** Prometheus Alert Rules, Alertmanager
- **Notifications:** Slack Incoming Webhooks
- **Metrics:** Prometheus Client Library
- **Environment:** Linux

## Key Features

### 1. Containerized Application

- Flask application packaged using Docker.
- Non-root container execution.
- Gunicorn application server.
- Health, latency simulation, error simulation, and metrics endpoints.
- Kubernetes Deployment with two application replicas.

### 2. Kubernetes Reliability

- Deployment-based application management.
- ClusterIP service for internal application access.
- Readiness and liveness probes.
- CPU and memory requests and limits.
- Kubernetes self-healing and replica management.
- Persistent storage for Prometheus and Grafana.

### 3. Monitoring and Observability

Prometheus discovers application Pods through Kubernetes service discovery and scrapes their annotated metrics endpoints.

Application metrics include:

- `app_requests_total` — application request count.
- `app_http_errors_total` — HTTP error count.
- `app_request_latency_seconds` — request latency histogram.

Grafana dashboard panels include:

- Healthy application replicas.
- HTTP request rate.
- P95 and P99 request latency.
- HTTP 5xx error rate.
- HTTP 5xx error percentage.

### 4. Alerting and Slack Integration

Prometheus evaluates application reliability rules and forwards alerts to Alertmanager.

Configured alerts:

| Alert | Purpose |
|---|---|
| `SREApplicationDown` | Detects application availability issues |
| `SREHighHTTP5xxErrorRate` | Detects elevated HTTP 5xx errors |
| `SREHighApplicationLatency` | Detects elevated P95 request latency |

Alertmanager groups and routes notifications to Slack. Both firing and resolved notifications have been tested end to end.

### 5. Failure Simulation and Recovery

The following scenarios were simulated and investigated:

1. Pod crash and Kubernetes self-healing.
2. Readiness probe failure and traffic isolation.
3. Liveness probe failure and automatic container restart.
4. Application HTTP 5xx error spike.
5. Kubernetes Service connectivity failure.
6. CPU and memory resource pressure investigation.
7. Application latency degradation.

These exercises demonstrate failure detection, investigation, mitigation, and recovery.

## SRE Runbooks

Troubleshooting procedures include investigation steps, mitigation guidance, escalation considerations, and L2 guardrails.

| Runbook | Description |
|---|---|
| [Application Down](runbooks/SREApplicationDown.md) | Investigating application availability failures |
| [High HTTP 5xx Error Rate](runbooks/SREHighHTTP5xxErrorRate.md) | Investigating application server errors |
| [High Application Latency](runbooks/SREHighApplicationLatency.md) | Investigating elevated response times |

See the [Runbooks Index](runbooks/README.md) for the complete documentation.

## Repository Structure

```text
.
├── app/
│   ├── app.py
│   └── requirements.txt
├── docs/
│   └── architecture.md
├── kubernetes/
│   ├── alertmanager/
│   ├── app-deployment.yaml
│   ├── app-service.yaml
│   ├── grafana-datasource.yaml
│   ├── grafana-deployment.yaml
│   ├── grafana-pvc.yaml
│   ├── grafana-service.yaml
│   ├── nginx-deployment.yaml
│   ├── prometheus-alert-rules.yaml
│   ├── prometheus-config.yaml
│   ├── prometheus-deployment.yaml
│   ├── prometheus-pvc.yaml
│   └── prometheus-service.yaml
├── runbooks/
│   ├── README.md
│   ├── SREApplicationDown.md
│   ├── SREHighApplicationLatency.md
│   └── SREHighHTTP5xxErrorRate.md
├── .gitignore
├── Dockerfile
└── README.md
```

## Deployment Overview

The project was developed and tested in a single-node k3s Kubernetes lab.

High-level deployment workflow:

1. Build the Flask application Docker image.
2. Make the image available to the Kubernetes cluster.
3. Create the required Kubernetes Secrets for sensitive configuration.
4. Deploy the application and supporting Kubernetes resources.
5. Verify application Pods, Services, and health endpoints.
6. Access Grafana and verify the Prometheus datasource.
7. Verify Prometheus targets and alert rules.
8. Verify Alertmanager routing and Slack notifications.

Sensitive values such as Slack webhook URLs and Grafana administrator credentials must be supplied through Kubernetes Secrets. They are not committed to this repository.

## Current Lab Scope and Limitations

This is a learning and portfolio environment, not a production high-availability deployment.

- Runs on a single-node k3s cluster.
- Prometheus scrapes application-level metrics; container CPU and memory metrics are not currently scraped into Prometheus.
- Persistent volumes use local-path storage on the cluster node.
- No multi-node failover or external backup strategy is configured.
- The application is a demonstration workload, not a production business application.

These limitations distinguish implemented capabilities from potential future improvements.

## Project Screenshots

### Grafana SRE Monitoring Dashboard

![Grafana SRE Monitoring Dashboard](docs/grafana-dashboard-overview.png)

### Application Latency and HTTP Error Monitoring

![Grafana Latency and Error Panels](docs/grafana-latency-errors.png)

### Slack Alerting Integration

The Alertmanager integration delivers both firing and resolved notifications to Slack, including application recovery messages.

![Slack Firing and Resolved Alert Notifications](docs/slack-alert-notifications.png)

## Future Improvements

- Integrate container-level resource metrics into Prometheus.
- Add automated deployment and validation through CI/CD.
- Introduce infrastructure provisioning using Terraform.
- Expand alert coverage and service-level indicators.
- Explore multi-node deployment and resilient storage.

---

**Project Focus:** Kubernetes | Site Reliability Engineering | Observability | Monitoring | Alerting | Incident Response
