# kube-healthcheck (khs)
A CLI tool to check the health of your Kubernetes clusters — pods with high restarts, degraded deployments, and expiring certificates, all in one command.

```
$ khs check --namespace default

┌─────────────────────────────────────┐
│        Cluster Health Report        │
└─────────────────────────────────────┘

[!] Pods with high restarts
    nginx-6fbbdc48 — 12 restarts (namespace: default)

[✓] Deployments — all healthy

[!] Expiring certificates
    tls-secret — expires in 7 days (namespace: default)
```

## Usage
```bash
khs check                        # check all namespaces
khs check --namespace default    # check a specific namespace
khs check --output json          # JSON output
khs check --threshold 5          # custom restart threshold
```

## Checks
- **Pods** — flags pods with restart count above threshold (default: 5)
- **Deployments** — flags deployments where ready replicas < desired replicas
- **Certificates** — flags TLS secrets expiring within 30 days

## Status
🚧 Work in progress