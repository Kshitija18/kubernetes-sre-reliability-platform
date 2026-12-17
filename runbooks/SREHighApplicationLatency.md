# Runbook: SREHighApplicationLatency

## 1. Alert Overview
- Alert: SREHighApplicationLatency
- Severity: Warning
- Namespace: sre-lab
- Trigger: P95 request latency exceeds 1.5 seconds over a 5-minute window for at least 1 minute.

## 2. Impact
Users may experience slow responses, delayed transactions and degraded application performance.

## 3. Initial Investigation

Check application Pod status and restarts:

```bash
kubectl get pods -n sre-lab -l app=sre-reliability-app
```

Check resource usage:

```bash
kubectl top pods -n sre-lab
kubectl top nodes
```

Check recent application logs:

```bash
kubectl logs -l app=sre-reliability-app \
  -n sre-lab --all-containers=true \
  --since=15m --prefix=true
```

## 4. Troubleshooting

### A. Confirm P95 latency in Prometheus

```promql
histogram_quantile(
  0.95,
  sum by (le) (
    rate(app_request_latency_seconds_bucket{
      namespace="sre-lab"
    }[5m])
  )
)
```

Check P99 latency:

```promql
histogram_quantile(
  0.99,
  sum by (le) (
    rate(app_request_latency_seconds_bucket{
      namespace="sre-lab"
    }[5m])
  )
)
```

Check incoming request rate:

```promql
sum(rate(app_requests_total{namespace="sre-lab"}[5m]))
```

Allow enough traffic for meaningful histogram observations. A missing or NaN quantile does not automatically mean the application is unhealthy.

### B. Check resource pressure

```bash
kubectl top pods -n sre-lab
kubectl describe pod <pod-name> -n sre-lab
```

Review:
- CPU and memory usage against configured limits.
- CPU throttling evidence, where available.
- Container restarts and OOM events.
- Node resource pressure and scheduling conditions.

### C. Check application behavior

Review logs for slow operations, errors or repeated requests.

Check whether latency affects all replicas or only one.

Verify Service endpoints:

```bash
kubectl get endpointslice -n sre-lab \
  -l kubernetes.io/service-name=sre-reliability-service
```

Correlate the latency increase with recent deployment or configuration changes.

## 5. Mitigation and Recovery

- Identify whether the issue is application-wide or isolated to a replica.
- Investigate resource pressure and application-level delays.
- Engage the application owner if code or dependency optimization is required.
- Coordinate authorized rollback if a recent change caused the degradation.
- Recheck P95 latency after mitigation.

Confirm that the alert resolves and normal application responses are restored.

## 6. Escalation Criteria

Escalate to the application or L3 platform team when:
- Latency remains elevated despite healthy Pods.
- Resource saturation or node-level issues are suspected.
- Application code or dependency investigation is required.
- L2 cannot identify the source of degradation.

Include P95/P99 values, request rate, Pod resource usage, logs and recent change information.

## 7. L2 Guardrails

- Do not increase CPU or memory limits without resource assessment and approval.
- Do not scale replicas without confirming capacity and authorization.
- Do not restart Pods solely to clear a latency alert.
- Do not make application code changes directly.
- Preserve metrics and logs for RCA.

Note: The lab application includes an intentional /slow endpoint that introduces approximately two seconds of delay for testing. This is a controlled simulation, not an external dependency or production latency source.
