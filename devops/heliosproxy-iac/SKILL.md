---
name: heliosproxy-iac
description: Deploy HeliosProxy via Kubernetes operator (CRD), Terraform provider, or Pulumi. Quick-start per surface and which to pick when. Use when the user says "operator", "Kubernetes", "CRD", "HeliosProxy resource", "Terraform", "TF provider", "Pulumi", or "IaC".
allowed-tools: Bash(kubectl *), Bash(helm *), Bash(terraform *), Bash(pulumi *), Read
related: [heliosproxy-overview, heliosproxy-install, heliosproxy-config]
---

# Infrastructure-as-Code Surfaces

To deploy HeliosProxy on Kubernetes, use standard manifests with a
`heliosdb-proxy check` initContainer: see Recipe 2 and the
[Kubernetes deployment guide](https://heliosdb.com/docs/proxy/deployment/kubernetes/).

Three companion projects manage the proxy as a resource: the Kubernetes
operator with its Helm chart, the Terraform provider and the Pulumi
provider. Both providers work through the operator. **Operator 0.2.0 does
not start the published proxy images yet** (it runs a command the images do
not have); `operator/README.md` in the repository lists this and its other
limits. Contact: [sales@heliosdb.com](mailto:sales@heliosdb.com).

🟠 Mutating — IaC tools modify live cluster state.

## Pick a surface

| Surface | Best for | Reference |
|---|---|---|
| **Standard manifests** | Every deployment today | `docs/deployment/kubernetes.md` |
| **Kubernetes operator** + `HeliosProxy` CRD | Kubernetes-native lifecycle & status reconciliation | `operator/README.md` (limits: "Status") |
| **Terraform provider** | HCL pipelines, needs the operator in the cluster | `terraform/README.md` |
| **Pulumi provider** | TypeScript / Python IaC, needs the operator in the cluster | `terraform/README.md` |

## Recipes

### Recipe 1: Kubernetes operator quick-start

```bash
git clone https://github.com/HeliosDatabase/HeliosDB-Proxy-Operator.git
cd HeliosDB-Proxy-Operator
helm install heliosdb-proxy-operator ./charts/heliosdb-proxy-operator \
  --namespace heliosproxy --create-namespace
```

Declare a `HeliosProxy` custom resource:

```yaml
apiVersion: heliosproxy.dev/v1alpha1
kind: HeliosProxy
metadata:
  name: prod-proxy
  namespace: heliosproxy
spec:
  image: ghcr.io/heliosdatabase/hdb-heliosdb-proxy:3.5.0
  replicas: 2
  listenPort: 5432
  adminPort: 9090
  nodes:
    - host: pg-primary.db
      port: 5432
      role: primary
      weight: 100
    - host: pg-replica-1.db
      port: 5432
      role: standby
      weight: 100
  pool:
    maxConnections: 200
  admin:
    bearerTokenSecretRef:     # an existing Secret with the admin token
      name: helios-proxy-admin
      key: token
```

There are no fields for `[topology]`, `[runtime]` or node `tags`: use
standard manifests with your own `proxy.toml` for these.

```bash
kubectl apply -f heliosproxy.yaml
kubectl -n heliosproxy get heliosproxy prod-proxy -w
```

### Recipe 2: Standard Kubernetes `initContainer` validation (`heliosdb-proxy check`)

When deploying without the operator, run `heliosdb-proxy check --strict`
as an `initContainer` so invalid ConfigMaps or expired TLS secrets fail
before traffic shifts:

```yaml
initContainers:
  - name: config-check
    image: ghcr.io/heliosdatabase/hdb-heliosdb-proxy:3.5.0
    args: ["check", "-c", "/etc/heliosproxy/proxy.toml", "--strict"]
    volumeMounts:
      - name: proxy-config
        mountPath: /etc/heliosproxy
        readOnly: true
```

### Recipe 3: Terraform provider

```hcl
terraform {
  required_providers {
    heliosproxy = {
      source  = "heliosdatabase/heliosproxy"
      version = "~> 0.3"
    }
  }
}

provider "heliosproxy" {
  kube_context = "prod"     # KUBECONFIG is used by default
  namespace    = "heliosproxy"
}

resource "heliosproxy_instance" "prod" {
  name     = "prod-proxy"
  image    = "ghcr.io/heliosdatabase/hdb-heliosdb-proxy:3.5.0"
  replicas = 2

  nodes = [
    { host = "pg-primary.db",   port = 5432, role = "primary", weight = 100 },
    { host = "pg-replica-1.db", port = 5432, role = "standby", weight = 100 },
  ]
}
```

### Recipe 4: Pulumi (TypeScript)

```ts
import * as heliosproxy from "@pulumi/heliosproxy";

const prod = new heliosproxy.Instance("prod-proxy", {
  image:    "ghcr.io/heliosdatabase/hdb-heliosdb-proxy:3.5.0",
  replicas: 2,
  nodes: [
    { host: "pg-primary.db",   port: 5432, role: "primary", weight: 100 },
    { host: "pg-replica-1.db", port: 5432, role: "standby", weight: 100 },
  ],
});
```

### Recipe 5: Verify deployment & roll out an image upgrade

```bash
kubectl -n heliosproxy get all -l app.kubernetes.io/instance=prod-proxy
kubectl -n heliosproxy port-forward svc/prod-proxy 9090:9090
curl -s http://127.0.0.1:9090/capabilities | jq .

kubectl -n heliosproxy patch heliosproxy prod-proxy \
  --type merge \
  -p '{"spec":{"image":"ghcr.io/heliosdatabase/hdb-heliosdb-proxy:3.5.0"}}'
```

## Pitfalls

- **Pin explicit `3.x` image tags** (`ghcr.io/heliosdatabase/hdb-heliosdb-proxy:3.5.0`).
  Images since 3.5.0 are built with
  `--features all-features,postgres-topology,oads,observability`, older ones with
  `all-features,postgres-topology`.
- **A rollout ends client sessions.** A pod that is stopped finishes what is in
  flight and then ends each session with FATAL `57P01`; clients must reconnect.
- **Set `terminationGracePeriodSeconds: 75`** (longer than
  `shutdown_drain_timeout_secs = 60`) and wire `readinessProbe` to
  `/readyz` and `livenessProbe` to `/livez`.
- **Multi-proxy HA**: when running `replicas >= 2`, keep
  `[auto_promote] enabled = false` and let Patroni (or your external HA
  manager) promote standbys while each proxy tracks the leader via
  `[topology] provider = "patroni"` or `"postgres"`. The votes of
  `[fleet] quorum_promote` do not make `[auto_promote]` in several proxies safe.

## See also

- `heliosproxy-config` — rendered `proxy.toml` schema and `heliosdb-proxy check`
- `heliosproxy-shutdown` — pod drain and `terminationGracePeriodSeconds`
- `heliosproxy-health` — `/livez`, `/readyz`, and `/metrics/prometheus`
- Kubernetes deployment guide: <https://heliosdb.com/docs/proxy/deployment/kubernetes/>
