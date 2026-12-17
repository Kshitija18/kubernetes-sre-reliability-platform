# SRE Reliability Platform — Runbooks

This directory contains operational runbooks for the Prometheus alerts configured in the SRE Reliability Platform Kubernetes lab.

## Available Runbooks

| Alert | Severity | Runbook |
|---|---|---|
| SREApplicationDown | Critical | [Application Down](SREApplicationDown.md) |
| SREHighHTTP5xxErrorRate | Warning | [High HTTP 5xx Error Rate](SREHighHTTP5xxErrorRate.md) |
| SREHighApplicationLatency | Warning | [High Application Latency](SREHighApplicationLatency.md) |

## Standard Troubleshooting Workflow

1. Confirm the alert state and scope.
2. Check Kubernetes Deployment, Pod and Service health.
3. Review application logs, events and resource usage.
4. Correlate symptoms with recent changes.
5. Apply only approved mitigation.
6. Verify service recovery and alert resolution.
7. Document evidence and escalate when required.

## Operational Scope

These runbooks are written for the SRE Reliability Platform lab and its `sre-lab` namespace. Commands and resource names should be adapted before use in another environment.

All production changes must follow the applicable authorization and change-management process.
