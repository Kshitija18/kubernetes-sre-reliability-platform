# Runbook: SREHighHTTP5xxErrorRate

## 1. Alert Overview
- Alert: SREHighHTTP5xxErrorRate
- Severity: Warning
- Namespace: sre-lab
- Trigger: HTTP 5xx error rate exceeds 0.5 errors/second over a 5-minute window for at least 1 minute.

## 2. Impact
Users may experience failed requests, degraded application functionality or intermittent service errors.

## 3. Initial Investigation

Check application Pods and recent restarts:

```bash
kubectl get pods -n sre-lab -l app=sre-reliability-app
```

Check application logs:

```bash
kubectl logs -l app=sre-reliability-app \
  -n sre-lab --all-containers=true \
  --since=15m --prefix=true
```

Check recent events:

```bash
kubectl get events -n sre-lab \
  --sort-by=.lastTimestamp | tail -20
```

## 4. Troubleshooting

### A. Confirm the error rate in Prometheus

```promql
sum(rate(app_http_errors_total{namespace="sre-lab"}[5m]))
```

Check total request rate:

```promql
sum(rate(app_requests_total{namespace="sre-lab"}[5m]))
```

Check the HTTP error percentage:

```promql
100 *
sum(rate(app_http_errors_total{namespace="sre-lab"}[5m]))
/
sum(rate(app_requests_total{namespace="sre-lab"}[5m]))
```

If the denominator is zero, the percentage query may return no value. Check traffic volume before interpreting the result.

### B. Inspect application logs

Look for:
- Repeated HTTP 500 responses.
- Application exceptions or stack traces.
- Errors occurring across multiple replicas.
- A correlation with recent deployments or configuration changes.

```bash
kubectl logs <pod-name> -n sre-lab --since=15m
```

### C. Check Service and Pod health

```bash
kubectl get svc sre-reliability-service -n sre-lab

kubectl get endpointslice -n sre-lab \
  -l kubernetes.io/service-name=sre-reliability-service

kubectl describe deployment sre-reliability-app -n sre-lab
```

Check whether healthy endpoints are available and whether Pods are restarting or failing probes.

## 5. Mitigation and Recovery

- Identify whether errors are isolated to one replica or affect all replicas.
- Correlate error onset with recent deployments or configuration changes.
- Engage the application owner if code-level errors are suspected.
- If an approved recent change caused the issue, coordinate rollback through the change process.
- Recheck the Prometheus error-rate query after mitigation.

Confirm that the alert resolves and application requests return expected responses.

## 6. Escalation Criteria

Escalate to the application development or L3 team when:
- Application exceptions persist.
- Errors originate from application logic or dependencies.
- A code or configuration change is required.
- L2 troubleshooting cannot identify the source.

Provide timestamps, affected Pods, relevant logs, error rate and recent change details.

## 7. L2 Guardrails

- Do not modify application code directly in the cluster.
- Do not suppress or delete alert rules to clear the alert.
- Do not restart all replicas as the first troubleshooting step.
- Do not roll back deployments without authorization.
- Preserve error logs and evidence for RCA.

Note: The lab application includes an intentional /error endpoint for failure simulation. Do not mistake a controlled test for an unexpected production incident.
