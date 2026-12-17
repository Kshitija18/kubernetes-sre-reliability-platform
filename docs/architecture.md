# SRE Reliability Platform — Architecture

```mermaid
flowchart TB
    User["User / Test Client"]

    subgraph K8S["Kubernetes Cluster — k3s"]
        subgraph APP["Application Layer"]
            SVC["Application Service<br/>ClusterIP :80"]
            POD1["Flask Application Pod 1<br/>Gunicorn :5000"]
            POD2["Flask Application Pod 2<br/>Gunicorn :5000"]
            SVC --> POD1
            SVC --> POD2
        end

        subgraph MON["Monitoring Layer"]
            PROM["Prometheus<br/>Scrape :30s<br/>Evaluate rules :30s"]
            RULES["Prometheus Alert Rules<br/>Application Down<br/>HTTP 5xx Rate<br/>P95 Latency"]
            GRAF["Grafana<br/>Dashboards :3000"]
            PROMPVC[("Prometheus PVC<br/>TSDB data")]
            GRAFPVC[("Grafana PVC<br/>Dashboard data")]
        end

        subgraph ALERT["Alerting Layer"]
            AM["Alertmanager :9093"]
            SECRET["Kubernetes Secret<br/>Slack Webhook URL"]
        end

        KAPI["Kubernetes API Server<br/>Pod Discovery"]
        RBAC["ServiceAccount + RBAC<br/>Pod get / list / watch"]
    end

    Slack["Slack Channel<br/>#sre-alerts"]
    Browser["User Browser<br/>Grafana UI"]

    User -->|"HTTP requests"| SVC

    POD1 -->|"/metrics"| PROM
    POD2 -->|"/metrics"| PROM

    PROM -->|"Pod discovery"| KAPI
    RBAC -->|"Authorizes discovery"| KAPI

    PROM -->|"Loads and evaluates"| RULES
    PROM -->|"Firing / Resolved alerts"| AM
    SECRET -->|"Webhook credential"| AM
    AM -->|"Incoming Webhook"| Slack

    GRAF -->|"PromQL queries"| PROM
    PROM -->|"Stores time-series data"| PROMPVC
    GRAF -->|"Stores dashboards"| GRAFPVC

    Browser <-->|"Port-forward + SSH tunnel"| GRAF

    POD1 -.->|"Readiness / Liveness probes"| K8S
    POD2 -.->|"Readiness / Liveness probes"| K8S

    classDef app fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef monitor fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef alert fill:#ffedd5,stroke:#ea580c,color:#7c2d12
    classDef storage fill:#f3e8ff,stroke:#9333ea,color:#581c87

    class POD1,POD2,SVC app
    class PROM,GRAF,RULES,KAPI,RBAC monitor
    class AM,SECRET,Slack alert
    class PROMPVC,GRAFPVC storage
```

## Architecture notes

- The application is deployed as two Flask/Gunicorn replicas.
- The Kubernetes ClusterIP Service routes application traffic to healthy Pods.
- Kubernetes readiness and liveness probes check the `/health` endpoint.
- Prometheus discovers annotated Pods through Kubernetes service discovery using its ServiceAccount and RBAC permissions.
- Prometheus scrapes `/metrics` directly from each application Pod.
- Prometheus evaluates three alert rules: application availability, HTTP 5xx error rate, and P95 application latency.
- Alertmanager routes firing and resolved notifications to the Slack `#sre-alerts` channel using a webhook stored in a Kubernetes Secret.
- Grafana queries Prometheus for monitoring dashboards.
- Prometheus and Grafana use persistent volume claims for their data.

## Scope note

This lab monitors application-level metrics. Kubernetes cAdvisor/container CPU and memory metrics are not currently scraped by Prometheus.
