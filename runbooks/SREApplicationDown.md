# Runbook: SREApplicationDown

## 1. Alert Overview
- Alert: SREApplicationDown
- Severity: Critical
- Namespace: sre-lab
- Trigger: No healthy application replicas detected for at least 1 minute.
- Prometheus evaluation: 30 seconds

## 2. Impact
The application may be unavailable to users. Requests may fail because no healthy application replicas are available.

## 3. Initial Investigation

Check the Deployment and replica status:

```bash
kubectl get deployment sre-reliability-app -n sre-lab
kubectl get pods -n sre-lab -l app=sre-reliability-app -o wide
```

Check the application Service and endpoints:

```bash
kubectl get svc sre-reliability-service -n sre-lab
kubectl get endpointslice -n sre-lab \
  -l kubernetes.io/service-name=sre-reliability-service
```

Check recent namespace events:

```bash
kubectl get events -n sre-lab \
  --sort-by=.lastTimestamp | tail -20
```

## 4. Troubleshooting

### A. Pods are in CrashLoopBackOff

```bash
kubectl describe pod <pod-name> -n sre-lab
kubectl logs <pod-name> -n sre-lab --previous
kubectl logs <pod-name> -n sre-lab
```

Investigate application errors, failed startup, probe failures and container termination reasons.

### B. Pods are in Pending

```bash
kubectl describe pod <pod-name> -n sre-lab
kubectl describe nodes
kubectl get events -n sre-lab --sort-by=.lastTimestamp
```

Check resource constraints, scheduling failures, node health and image-pull errors.

### C. Pods are Running but not Ready

```bash
kubectl describe pod <pod-name> -n sre-lab
kubectl get pods -n sre-lab -l app=sre-reliability-app
```

Check readiness probe failures, application health endpoint and container logs.

### D. Pods are healthy but Prometheus reports the alert

Check the Prometheus query:

```promql
sum(up{
  job="kubernetes-pods",
  namespace="sre-lab",
  pod=~"sre-reliability-app-.*"
})
```

Verify scrape annotations, Prometheus targets and Pod discovery.

## 5. Mitigation and Recovery

After identifying the cause:

- Correct the application or configuration issue through the approved process.
- If a recent deployment caused the issue, coordinate an authorized rollback.
- If replicas were unintentionally reduced, restore the approved replica count.

For this lab, the expected replica count is two:

```bash
kubectl scale deployment sre-reliability-app \
  --replicas=2 -n sre-lab

kubectl rollout status deployment/sre-reliability-app -n sre-lab
kubectl get pods -n sre-lab -l app=sre-reliability-app
```

Verify the application health endpoint:

```bash
kubectl run curl-test-recovery -n sre-lab \
  --image=curlimages/curl:latest \
  --restart=Never --command -- \
  curl -fsS http://sre-reliability-service/health
```

Clean up the temporary test Pod after checking:

```bash
kubectl delete pod curl-test-recovery -n sre-lab
```

## 6. Escalation Criteria

Escalate to the relevant L3/platform or application team when:
- Application failures persist after L2 checks.
- Node or cluster health issues affect scheduling.
- Container image or deployment configuration requires ownership changes.
- The issue requires application code or infrastructure changes outside L2 authorization.

Include Pod events, logs, deployment status, affected replicas and troubleshooting performed.

## 7. L2 Guardrails

- Do not delete Deployments, Services, PVCs or namespaces.
- Do not repeatedly restart failing Pods without identifying the cause.
- Do not modify production replica counts without authorization.
- Do not perform rollbacks without confirming the change and obtaining approval.
- Preserve relevant logs and events before cleanup.
