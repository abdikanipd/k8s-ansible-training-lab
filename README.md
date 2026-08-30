<div align="center">

# ☸️ Kubernetes Platform Engineering Lab

### Ansible-Driven Kubernetes Application Platform with HA PostgreSQL, CloudNativePG, Nginx, GitHub Actions & GHCR

<br/>

[![Kubernetes](https://img.shields.io/badge/Kubernetes-1.34-326CE5?logo=kubernetes\&logoColor=white)](https://kubernetes.io/)
[![Ansible](https://img.shields.io/badge/Ansible-Infrastructure_as_Code-EE0000?logo=ansible\&logoColor=white)](https://www.ansible.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-HA_Cluster-4169E1?logo=postgresql\&logoColor=white)](https://www.postgresql.org/)
[![CloudNativePG](https://img.shields.io/badge/CloudNativePG-Operator-336791)](https://cloudnative-pg.io/)
[![Python](https://img.shields.io/badge/Python-Flask-3776AB?logo=python\&logoColor=white)](https://www.python.org/)
[![Nginx](https://img.shields.io/badge/Nginx-Reverse_Proxy-009639?logo=nginx\&logoColor=white)](https://nginx.org/)
[![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-CI%2FCD-2088FF?logo=githubactions\&logoColor=white)](https://github.com/features/actions)
[![GHCR](https://img.shields.io/badge/GHCR-Container_Registry-181717?logo=github\&logoColor=white)](https://ghcr.io/)

<br/>

[![Build Training Application](https://github.com/abdikanipd/k8s-ansible-training-lab/actions/workflows/build-app.yml/badge.svg)](https://github.com/abdikanipd/k8s-ansible-training-lab/actions/workflows/build-app.yml)

<br/>

> **A hands-on platform engineering project demonstrating Kubernetes workload orchestration, Infrastructure-as-Code, PostgreSQL high availability, CI/CD, container security, persistent storage, reverse proxying and operational troubleshooting.**

<br/>

**Repository**

`abdikanipd/k8s-ansible-training-lab`

</div>

---

# 📌 Overview

This repository implements a complete Kubernetes training platform managed through **Ansible**.

Rather than deploying individual Kubernetes manifests manually, the environment is built around a repeatable and declarative workflow:

```text
Git
 ↓
GitHub
 ↓
GitHub Actions
 ↓
Docker Build
 ↓
GitHub Container Registry
 ↓
Kubernetes
 ↓
Ansible Reconciliation
 ↓
Running Platform
```

The project is intentionally designed around a small application so the primary focus remains on:

* Kubernetes architecture
* application delivery
* infrastructure automation
* database high availability
* CI/CD
* containerization
* secrets management
* persistent storage
* service discovery
* reverse proxy architecture
* operational troubleshooting
* infrastructure reconciliation

The application itself is a **Training Lab Completion Tracker**.

Trainees can be registered and their completion status can be stored persistently in PostgreSQL.

---

# ✨ Platform Highlights

| Capability                   | Implementation                    |
| ---------------------------- | --------------------------------- |
| ☸️ Container orchestration   | Kubernetes                        |
| 🤖 Infrastructure automation | Ansible                           |
| 🐘 Database HA               | CloudNativePG + PostgreSQL        |
| 💾 Persistent data           | Kubernetes PVC + `local-path`     |
| 🐍 Application               | Flask + Gunicorn                  |
| 🌐 Reverse proxy             | Nginx ×2                          |
| 🔄 CI/CD                     | GitHub Actions                    |
| 📦 Image registry            | GitHub Container Registry         |
| 🔐 Secret management         | Ansible Vault + Kubernetes Secret |
| ❤️ Health validation         | Liveness + readiness probes       |
| 🌍 External access           | Kubernetes NodePort               |
| 🧩 Configuration             | Jinja2 templates                  |
| 🔁 Reconciliation            | Idempotent Ansible playbooks      |

---

# 🏗️ Platform Architecture

```mermaid
flowchart TB

    USER["🌍 Browser / User"]

    NODE["☸️ Kubernetes Node<br/>Public Network"]

    NODEPORT["🌐 NodePort<br/>TCP 30081"]

    NGINXSVC["Nginx Service<br/>NodePort"]

    subgraph PROXY["Reverse Proxy Tier"]
        NGINX1["Nginx Pod #1"]
        NGINX2["Nginx Pod #2"]
    end

    APPSVC["training-app Service<br/>ClusterIP :8000"]

    subgraph APP_LAYER["Application Tier"]
        APP["🐍 Flask + Gunicorn<br/>1 Replica"]
    end

    DBSVC["training-db-rw<br/>Stable Write Service :5432"]

    subgraph DATABASE["CloudNativePG PostgreSQL Cluster"]
        PRIMARY[("🐘 PostgreSQL<br/>PRIMARY")]
        REPLICA[("🐘 PostgreSQL<br/>REPLICA")]
    end

    PVC1["💾 PVC<br/>2 GiB"]
    PVC2["💾 PVC<br/>2 GiB"]

    USER --> NODE
    NODE --> NODEPORT
    NODEPORT --> NGINXSVC

    NGINXSVC --> NGINX1
    NGINXSVC --> NGINX2

    NGINX1 --> APPSVC
    NGINX2 --> APPSVC

    APPSVC --> APP

    APP --> DBSVC

    DBSVC --> PRIMARY

    PRIMARY -. streaming replication .-> REPLICA

    PRIMARY --> PVC1
    REPLICA --> PVC2
```

---

# 🔀 Request Flow

A normal application request travels through several abstraction layers:

```text
Browser
   │
   ▼
Kubernetes Node Public IP
   │
   ▼
TCP :30081
   │
   ▼
NodePort Service
   │
   ▼
Nginx Service
   │
   ├───────────────┐
   ▼               ▼
Nginx #1        Nginx #2
   │               │
   └───────┬───────┘
           ▼
 training-app Service
        :8000
           │
           ▼
 Flask + Gunicorn
           │
           ▼
 training-db-rw
        :5432
           │
           ▼
 PostgreSQL PRIMARY
           │
     replication
           │
           ▼
 PostgreSQL REPLICA
```

A key design principle is that workloads communicate using **Kubernetes Service DNS**, not pod IP addresses.

For example:

```text
Nginx
  ↓
training-app:8000
```

and:

```text
Training App
  ↓
training-db-rw:5432
```

This allows Kubernetes and CloudNativePG to replace pods without changing application configuration.

---

# 🧱 Technology Stack

## Infrastructure

| Technology        | Role                               |
| ----------------- | ---------------------------------- |
| Kubernetes        | Container orchestration            |
| Ansible           | Infrastructure-as-Code             |
| Jinja2            | Kubernetes manifest templating     |
| `kubernetes.core` | Kubernetes management from Ansible |

## Data Layer

| Technology    | Role                 |
| ------------- | -------------------- |
| PostgreSQL    | Application database |
| CloudNativePG | PostgreSQL operator  |
| PVC           | Database persistence |
| local-path    | Lab StorageClass     |

## Application Layer

| Technology | Role                |
| ---------- | ------------------- |
| Python     | Application runtime |
| Flask      | Web application     |
| Gunicorn   | WSGI server         |
| psycopg    | PostgreSQL driver   |

## Edge Layer

| Technology         | Role                     |
| ------------------ | ------------------------ |
| Nginx              | Reverse proxy            |
| Kubernetes Service | Internal load balancing  |
| NodePort           | External training access |

## Delivery Pipeline

| Technology     | Role                  |
| -------------- | --------------------- |
| Git            | Source control        |
| GitHub         | Source repository     |
| GitHub Actions | CI/CD                 |
| Docker         | Application packaging |
| GHCR           | Image registry        |

---

# 📂 Repository Structure

```text
k8s-ansible-training-lab/
│
├── .github/
│   └── workflows/
│       └── build-app.yml
│
├── app/
│   ├── app.py
│   ├── Dockerfile
│   ├── requirements.txt
│   │
│   └── templates/
│       └── index.html
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── DEPLOYMENT.md
│   ├── OPERATIONS.md
│   ├── SECURITY.md
│   └── TROUBLESHOOTING.md
│
├── group_vars/
│   ├── all.yml
│   ├── vault.example.yml
│   └── vault.yml
│
├── inventory/
│
├── playbooks/
│   ├── 00-preflight.yml
│   ├── 01-namespace.yml
│   ├── 02-cnpg-operator.yml
│   ├── 03-postgresql.yml
│   ├── 04-training-app.yml
│   ├── 05-nginx.yml
│   └── 99-deploy-all.yml
│
├── templates/
│   ├── postgresql-cluster.yml.j2
│   ├── training-app.yml.j2
│   ├── nginx.conf.j2
│   └── nginx-stack.yml.j2
│
├── ansible.cfg
├── requirements.yml
├── .gitignore
└── README.md
```

---

# ⚙️ Core Lab Configuration

The main configuration is centralized in:

```text
group_vars/all.yml
```

Core platform values:

```yaml
k8s_namespace: "abdikani"

postgres_cluster_name: "training-db"
postgres_instances: 2

postgres_database: "trainingdb"
postgres_app_user: "training_app"

postgres_storage_class: "local-path"
postgres_storage_size: "2Gi"

training_app_name: "training-app"
training_app_replicas: 1

training_app_image: "ghcr.io/abdikanipd/abdikani-training-app:latest"

nginx_replicas: 2
nginx_node_port: 30081
```

This creates the following desired state:

```text
Namespace
   └── abdikani

PostgreSQL
   ├── Primary
   └── Replica

Training Application
   └── 1 Pod

Nginx
   ├── Pod #1
   └── Pod #2

External Access
   └── NodePort 30081
```

---

# 🐘 PostgreSQL High Availability

PostgreSQL is managed using **CloudNativePG**.

The desired cluster contains:

```text
training-db
│
├── PostgreSQL Instance #1
│
│     PRIMARY
│
└── PostgreSQL Instance #2
      REPLICA
```

Each database instance receives its own persistent volume.

```text
training-db-1
     │
     ▼
PVC 2 GiB

training-db-2
     │
     ▼
PVC 2 GiB
```

CloudNativePG manages:

* PostgreSQL initialization
* primary election
* replication
* cluster lifecycle
* service generation
* failover logic
* pod replacement
* database health

---

# 🔌 Stable Database Connectivity

The application does **not** connect directly to:

```text
training-db-1
```

or:

```text
training-db-2
```

Instead it connects to:

```text
training-db-rw:5432
```

This is the stable CloudNativePG writable service.

Architecture:

```text
Flask Application
       │
       ▼
training-db-rw
       │
       ▼
Current Primary
```

If CloudNativePG changes the primary instance, the application configuration does not need to change.

---

# 💾 Persistent Storage

Current storage:

```yaml
storageClass: local-path
size: 2Gi
```

Each PostgreSQL instance has independent persistent storage.

Verify:

```bash
kubectl get pvc -n abdikani
```

Example logical state:

```text
NAME             STATUS   CAPACITY
training-db-1    Bound    2Gi
training-db-2    Bound    2Gi
```

> ⚠️ `local-path` is suitable for this lab but is not equivalent to distributed high-availability storage.

Production platforms should evaluate:

* Ceph
* Longhorn
* OpenEBS
* cloud block storage
* replicated CSI storage
* snapshot policies
* backup policies
* restore testing

---

# 🐍 Training Application

The application is implemented using:

```text
Python
  ↓
Flask
  ↓
Gunicorn
  ↓
psycopg
  ↓
PostgreSQL
```

The app supports:

* adding trainees
* storing trainee names
* tracking completion
* toggling lab status
* persistent PostgreSQL data
* database-backed health checks

---

# 🗃️ Application Data Model

The application creates a table similar to:

```sql
training_members
```

Core fields:

| Field          | Purpose                |
| -------------- | ---------------------- |
| `id`           | Unique trainee ID      |
| `name`         | Trainee name           |
| `lab_finished` | Completion state       |
| `created_at`   | Creation timestamp     |
| `updated_at`   | Modification timestamp |

Example:

| ID | Name       | Lab Finished |
| -: | ---------- | :----------: |
|  1 | Engineer A |       ✅      |
|  2 | Engineer B |       ⬜      |
|  3 | Engineer C |       ✅      |

---

# ❤️ Health Model

The application exposes:

```text
/healthz
```

The health endpoint validates both:

```text
Application
     +
Database Connection
```

Example healthy response:

```json
{
  "database": "connected",
  "status": "ok"
}
```

Kubernetes uses this endpoint for:

### Readiness Probe

Determines whether the application should receive traffic.

### Liveness Probe

Determines whether Kubernetes should restart the application.

---

# 🌐 Nginx Reverse Proxy Tier

The platform runs:

```text
2 Nginx replicas
```

Logical topology:

```text
Nginx Service
     │
 ┌───┴───┐
 │       │
 ▼       ▼
Nginx   Nginx
 #1      #2
 │       │
 └───┬───┘
     ▼
training-app
```

Nginx proxies application requests to:

```text
training-app:8000
```

Example upstream configuration:

```nginx
upstream training_backend {
    server training-app:8000;
    keepalive 16;
}
```

---

# 🌍 Public Lab Access

The training platform is externally exposed through:

```text
Kubernetes NodePort
```

Configured port:

```text
30081
```

Access pattern:

```text
http://<KUBERNETES_NODE_PUBLIC_IP>:30081
```

Health:

```bash
curl http://<KUBERNETES_NODE_PUBLIC_IP>:30081/healthz
```

Expected:

```text
ok
```

---

# 🔄 CI/CD Architecture

```mermaid
flowchart LR

    DEV["👨‍💻 Engineer"]

    LOCAL["Local Repository"]

    GITHUB["GitHub Repository"]

    ACTIONS["GitHub Actions"]

    DOCKER["Docker Build"]

    GHCR["GitHub Container Registry"]

    ANSIBLE["Ansible"]

    K8S["Kubernetes"]

    POD["Training App Pod"]

    DEV --> LOCAL

    LOCAL -->|git push| GITHUB

    GITHUB --> ACTIONS

    ACTIONS --> DOCKER

    DOCKER --> GHCR

    ANSIBLE --> K8S

    GHCR -->|Image Pull| K8S

    K8S --> POD
```

---

# 📦 Container Image Pipeline

Changes under:

```text
app/**
```

trigger:

```text
.github/workflows/build-app.yml
```

GitHub Actions then:

```text
Checkout
   ↓
Authenticate to GHCR
   ↓
Build Docker Image
   ↓
Push latest
   ↓
Push Git Commit SHA
```

Published image:

```text
ghcr.io/abdikanipd/abdikani-training-app:latest
```

An immutable SHA tag is also produced:

```text
ghcr.io/abdikanipd/abdikani-training-app:<git-sha>
```

---

# 🐳 Application Container

The container uses:

```dockerfile
FROM python:3.12-slim
```

and runs the application using:

```text
Gunicorn
```

The container is intentionally configured to run as a non-root user.

Example runtime model:

```text
Container
   │
   ├── UID 10001
   │
   ├── Flask
   │
   └── Gunicorn :8000
```

---

# 🔐 Security Model

Security is separated into several layers.

## 1. Source Control Security

Never commit:

```text
Ansible Vault secrets
private SSH keys
kubeconfig
tokens
passwords
certificate private keys
```

---

## 2. Ansible Vault

The real application database credential belongs in:

```text
group_vars/vault.yml
```

Example safe template:

```text
group_vars/vault.example.yml
```

Verify the real Vault is ignored:

```bash
git check-ignore -v group_vars/vault.yml
```

---

## 3. Kubernetes Secret

Ansible creates:

```text
training-db-app-secret
```

The application retrieves the password using:

```yaml
valueFrom:
  secretKeyRef:
    name: training-db-app-secret
    key: password
```

The password is therefore not hard-coded into the Kubernetes Deployment.

---

## 4. Container Hardening

Application controls include:

```yaml
runAsNonRoot: true

allowPrivilegeEscalation: false

capabilities:
  drop:
    - ALL
```

The workload also disables unnecessary ServiceAccount token mounting:

```yaml
automountServiceAccountToken: false
```

---

## 5. Resource Controls

Application resources:

```text
CPU requests
Memory requests
CPU limits
Memory limits
```

These prevent unconstrained workload resource consumption.

---

# 🤖 Ansible Deployment Model

Ansible owns the desired application platform state.

Deployment stages:

```text
00
 │
 ▼
Preflight
 │
 ▼
01 Namespace
 │
 ▼
02 CloudNativePG Validation
 │
 ▼
03 PostgreSQL
 │
 ▼
04 Training Application
 │
 ▼
05 Nginx
```

---

# 0️⃣ Stage 00 — Preflight

```bash
ansible-playbook playbooks/00-preflight.yml
```

Preflight validates important prerequisites such as:

* Kubernetes connectivity
* node readiness
* namespace configuration
* StorageClass availability
* persistent volume information
* application variables

---

# 1️⃣ Stage 01 — Namespace

```bash
ansible-playbook playbooks/01-namespace.yml
```

Desired namespace:

```text
abdikani
```

Verify:

```bash
kubectl get namespace abdikani
```

---

# 2️⃣ Stage 02 — CloudNativePG

```bash
ansible-playbook playbooks/02-cnpg-operator.yml
```

The cluster already contains a Helm-managed CloudNativePG operator.

Therefore the playbook validates:

```text
CloudNativePG CRD
      +
Operator Deployment
      +
Operator Availability
```

It deliberately avoids overwriting Helm-owned resources.

This prevents:

```text
Helm
  +
Ansible
```

from competing for ownership of the same operator resources.

---

# 3️⃣ Stage 03 — PostgreSQL

```bash
ansible-playbook \
  playbooks/03-postgresql.yml \
  --ask-vault-pass
```

Desired state:

```text
Cluster       training-db
Instances     2
Database      trainingdb
App User      training_app
Storage       2 GiB ×2
StorageClass  local-path
```

Verify:

```bash
kubectl get cluster training-db -n abdikani
```

Healthy state:

```text
INSTANCES   READY   STATUS
2           2       Cluster in healthy state
```

---

# 4️⃣ Stage 04 — Training Application

```bash
ansible-playbook playbooks/04-training-app.yml
```

Verify:

```bash
kubectl get deployment training-app -n abdikani
```

Desired state:

```text
READY
1/1
```

Pods:

```bash
kubectl get pods \
  -n abdikani \
  -l app=training-app \
  -o wide
```

---

# 5️⃣ Stage 05 — Nginx

```bash
ansible-playbook playbooks/05-nginx.yml
```

Desired state:

```text
Nginx replicas   2
Service type     NodePort
NodePort         30081
Backend          training-app:8000
```

Verify:

```bash
kubectl get deployment nginx -n abdikani
```

Expected:

```text
READY
2/2
```

---

# 🚀 Complete Deployment

When the master playbook is present:

```bash
ansible-playbook \
  playbooks/99-deploy-all.yml \
  --ask-vault-pass
```

Logical execution:

```text
Preflight
   ↓
Namespace
   ↓
CloudNativePG Validation
   ↓
PostgreSQL
   ↓
Application
   ↓
Nginx
   ↓
Ready Platform
```

---

# ✅ Platform Health Verification

## Pods

```bash
kubectl get pods -n abdikani -o wide
```

Expected logical state:

```text
training-db-1          1/1   Running
training-db-2          1/1   Running

training-app-*         1/1   Running

nginx-*                1/1   Running
nginx-*                1/1   Running
```

---

## Deployments

```bash
kubectl get deployment -n abdikani
```

Expected:

```text
NAME           READY
training-app   1/1
nginx          2/2
```

---

## Services

```bash
kubectl get svc -n abdikani
```

Expected service types include:

```text
training-app       ClusterIP
training-db-rw     ClusterIP
training-db-ro     ClusterIP
nginx              NodePort
```

---

## Database

```bash
kubectl get cluster training-db -n abdikani
```

Expected:

```text
2 instances
2 ready
healthy
```

---

# 🔎 Find the Current PostgreSQL Primary

```bash
PRIMARY_POD=$(kubectl get cluster training-db \
  -n abdikani \
  -o jsonpath='{.status.currentPrimary}')

echo "$PRIMARY_POD"
```

---

# 🧪 Query Application Data

```bash
kubectl exec \
  -n abdikani \
  "$PRIMARY_POD" \
  -- psql \
  -U postgres \
  -d trainingdb \
  -c "
SELECT
    id,
    name,
    lab_finished
FROM training_members
ORDER BY id;
"
```

---

# 📊 Operational Commands

## Application Logs

```bash
kubectl logs \
  -n abdikani \
  -l app=training-app \
  --tail=100
```

Follow:

```bash
kubectl logs \
  -n abdikani \
  -l app=training-app \
  -f
```

---

## Nginx Logs

```bash
kubectl logs \
  -n abdikani \
  -l app=nginx \
  --tail=100
```

---

## Kubernetes Events

```bash
kubectl get events \
  -n abdikani \
  --sort-by=.lastTimestamp
```

Useful for diagnosing:

```text
FailedScheduling
FailedMount
FailedBinding
ErrImagePull
ImagePullBackOff
probe failures
volume provisioning
container restarts
```

---

# 🔁 Rollout Operations

## Restart Training Application

```bash
kubectl rollout restart \
  deployment/training-app \
  -n abdikani
```

Watch:

```bash
kubectl rollout status \
  deployment/training-app \
  -n abdikani
```

---

## Restart Nginx

```bash
kubectl rollout restart \
  deployment/nginx \
  -n abdikani
```

---

# 🔄 Idempotency

A central goal of the project is **idempotent infrastructure management**.

Running:

```bash
ansible-playbook playbooks/05-nginx.yml
```

multiple times should not create:

```text
nginx2
nginx3
nginx-copy
```

Instead, Ansible reconciles:

```text
Current State
     ↓
Desired State
     ↓
Minimal Changes
```

The same principle applies to:

* namespace
* PostgreSQL
* application
* Nginx
* Kubernetes Services
* ConfigMaps
* Secrets

---

# 🛠️ Troubleshooting Matrix

| Symptom               | Likely Cause              | First Command          |
| --------------------- | ------------------------- | ---------------------- |
| `ErrImagePull`        | Registry/image issue      | `kubectl describe pod` |
| `ImagePullBackOff`    | Image unavailable/auth    | `kubectl get events`   |
| GHCR `403`            | Package visibility/auth   | Check GHCR package     |
| `manifest unknown`    | Missing image tag         | Check Actions build    |
| App `0/1`             | Probe/app startup failure | `kubectl logs`         |
| DB auth failure       | Secret mismatch           | App logs               |
| PostgreSQL `1/2`      | Replica/storage issue     | `kubectl get cluster`  |
| PVC Pending           | Storage issue             | `kubectl describe pvc` |
| NodePort collision    | Port already allocated    | `kubectl get svc -A`   |
| External access fails | Firewall/routing          | Test NodePort locally  |
| Ansible wait loops    | Kubernetes not ready      | Inspect pods/events    |

---

# 📦 GHCR Troubleshooting

If Kubernetes shows:

```text
ErrImagePull
```

inspect:

```bash
kubectl describe pod \
  -n abdikani \
  -l app=training-app
```

### `403 Forbidden`

Usually indicates:

```text
registry visibility
or
authentication
```

### `manifest unknown`

Usually indicates:

```text
requested tag does not exist
```

---

# 🐳 Docker Build Troubleshooting

An earlier example of an invalid Dockerfile command:

```dockerfile
CMD [
    "gunicorn",
    ...
]
```

can cause:

```text
unknown instruction: "gunicorn",
```

Correct exec form:

```dockerfile
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "1", "--threads", "4", "--timeout", "30", "app:app"]
```

---

# 🌐 NodePort Troubleshooting

NodePorts are **cluster-wide**, not namespace-local.

Before selecting a port:

```bash
kubectl get svc -A -o wide | grep 30081
```

Valid default Kubernetes NodePort range:

```text
30000–32767
```

Current lab port:

```text
30081
```

---

# 🧠 Important Architecture Decisions

## Why Ansible?

Ansible provides:

* declarative automation
* reusable playbooks
* variables
* assertions
* templating
* Vault
* Kubernetes integration
* repeatability
* readable Infrastructure-as-Code

---

## Why CloudNativePG?

Running PostgreSQL as a plain Deployment does not provide proper database lifecycle management.

CloudNativePG provides:

* primary/replica management
* PostgreSQL-aware lifecycle
* replication
* service management
* controlled failover
* database-specific health handling

---

## Why a Kubernetes Service?

Pod IP addresses are ephemeral.

Applications should communicate through:

```text
Service DNS
```

rather than:

```text
pod IP
```

---

## Why Nginx ×2?

Two reverse proxy replicas demonstrate:

* application entry-tier redundancy
* Service load balancing
* rolling updates
* anti-affinity
* stateless proxy design

---

## Why NodePort?

NodePort keeps the training environment easy to understand.

It clearly demonstrates:

```text
External Network
      ↓
Node
      ↓
Service
      ↓
Pods
```

without requiring a full ingress stack.

---

# ⚖️ Training Architecture vs Production Architecture

| Lab                    | Production Direction                 |
| ---------------------- | ------------------------------------ |
| NodePort               | Ingress / Gateway API / LoadBalancer |
| HTTP                   | HTTPS/TLS                            |
| `local-path`           | Durable replicated CSI               |
| `latest` image         | Immutable release tag                |
| 1 app replica          | Multi-replica app                    |
| Small resource limits  | Load-tested capacity                 |
| Manual Vault password  | Vault / External Secrets             |
| Basic logs             | Central observability                |
| No autoscaling         | HPA/VPA                              |
| No PDB                 | PodDisruptionBudget                  |
| Basic network controls | NetworkPolicy                        |
| Manual deployment      | GitOps                               |
| Single environment     | Dev/Staging/Production               |

---

# 🚀 Production Evolution Roadmap

```mermaid
flowchart LR

    LAB["Current Lab"]

    INGRESS["Ingress / Gateway API"]

    TLS["TLS + DNS"]

    STORAGE["Distributed Storage"]

    OBS["Prometheus + Grafana"]

    GITOPS["Argo CD / Flux"]

    SECURITY["NetworkPolicy + External Secrets"]

    HA["Application HA"]

    LAB --> INGRESS
    INGRESS --> TLS
    TLS --> STORAGE
    STORAGE --> OBS
    OBS --> GITOPS
    GITOPS --> SECURITY
    SECURITY --> HA
```

Potential next steps:

* Ingress Nginx or Gateway API
* DNS
* TLS with cert-manager
* Prometheus
* Grafana
* Loki
* Kubernetes NetworkPolicies
* Horizontal Pod Autoscaler
* PodDisruptionBudget
* distributed storage
* database backups
* disaster recovery
* Argo CD
* Flux
* External Secrets Operator
* HashiCorp Vault
* immutable application versions

---

# 🎓 Learning Outcomes

This project demonstrates practical experience with several DevOps and platform engineering domains.

## ☸️ Kubernetes

```text
Namespaces
Pods
Deployments
Services
NodePort
ConfigMaps
Secrets
PVCs
Labels
Selectors
Readiness Probes
Liveness Probes
Scheduling
Anti-Affinity
Resource Requests
Resource Limits
```

---

## 🤖 Ansible

```text
Playbooks
Jinja2
Variables
Assertions
Ansible Vault
kubernetes.core
Templates
Idempotency
Desired State
Validation
```

---

## 🐘 PostgreSQL

```text
Primary / Replica
Persistent Storage
Application Connectivity
CloudNativePG
Stable Write Services
Replication Concepts
```

---

## 🔄 DevOps

```text
Git
GitHub
Docker
GitHub Actions
GHCR
CI/CD
Infrastructure-as-Code
Automation
```

---

## 🏗️ Platform Engineering

```text
Service Abstraction
Health Checking
Workload Reconciliation
Layered Architecture
Configuration Management
Secret Separation
High Availability Concepts
Operational Troubleshooting
```

---

# 📚 Documentation

Detailed guides are available under `docs/`.

| Documentation                                 | Purpose                        |
| --------------------------------------------- | ------------------------------ |
| [🏗️ Architecture](docs/ARCHITECTURE.md)      | Architecture and traffic flows |
| [🚀 Deployment](docs/DEPLOYMENT.md)           | Full deployment process        |
| [🛠️ Operations](docs/OPERATIONS.md)          | Day-2 platform administration  |
| [🔐 Security](docs/SECURITY.md)               | Secrets and platform security  |
| [🚨 Troubleshooting](docs/TROUBLESHOOTING.md) | Failure diagnosis and recovery |

---

# 🔐 Repository Safety Checklist

Before every push:

```bash
git status
```

Check ignored Vault:

```bash
git check-ignore -v group_vars/vault.yml
```

Search tracked files for risky names:

```bash
git ls-files \
  | grep -E 'vault\.yml|id_ed25519|\.kube/config|\.pem$|\.key$'
```

Do not commit:

```text
group_vars/vault.yml
~/.ssh/*
~/.kube/config
private keys
tokens
passwords
```

---

# 🔎 Quick Platform Status

Use:

```bash
kubectl get pods \
  -n abdikani \
  -o wide
```

Then:

```bash
kubectl get deployment \
  -n abdikani
```

Then:

```bash
kubectl get svc \
  -n abdikani
```

Then:

```bash
kubectl get cluster training-db \
  -n abdikani
```

A healthy platform should logically show:

```text
┌─────────────────────────────────────────────┐
│                                             │
│   PostgreSQL             2 / 2   ✅         │
│   Training Application  1 / 1   ✅         │
│   Nginx                  2 / 2   ✅         │
│   NodePort               30081   ✅         │
│                                             │
└─────────────────────────────────────────────┘
```

---

# 🧪 Quick Endpoint Test

```bash
curl \
  http://<KUBERNETES_NODE_PUBLIC_IP>:30081/healthz
```

Expected:

```text
ok
```

Application:

```text
http://<KUBERNETES_NODE_PUBLIC_IP>:30081/
```

---

# 📋 Project Status

| Component              | Desired State |
| ---------------------- | ------------: |
| Namespace              |             ✅ |
| CloudNativePG Operator |   ✅ Validated |
| PostgreSQL Primary     |             ✅ |
| PostgreSQL Replica     |             ✅ |
| PostgreSQL PVC ×2      |             ✅ |
| Training Application   |   ✅ 1 Replica |
| GHCR Image             |             ✅ |
| GitHub Actions         |             ✅ |
| Nginx                  |  ✅ 2 Replicas |
| NodePort               |       ✅ 30081 |
| Ansible Automation     |             ✅ |
| Documentation          |             ✅ |

---

# 🌟 What This Project Demonstrates

This repository is more than a Kubernetes deployment example.

It demonstrates the full relationship between:

```text
Source Code
     +
Container Build
     +
Registry
     +
Infrastructure Automation
     +
Kubernetes
     +
Database
     +
Persistent Storage
     +
Networking
     +
Health Management
     +
Operational Troubleshooting
```

That integration is the core of modern:

```text
DevOps
Platform Engineering
Cloud Engineering
SRE
Infrastructure Automation
```

---

# 👨‍💻 Author

**Abdikani**

Platform / Infrastructure / Network Engineering Lab

GitHub:

`@abdikanipd`

---

<div align="center">

<br/>

# ☸️ Platform Engineering in Practice

### Kubernetes • Ansible • PostgreSQL • CloudNativePG • Docker • Nginx • GitHub Actions

<br/>

**Infrastructure as Code**

**High Availability**

**CI/CD**

**Container Engineering**

**Automation**

**Operations**

<br/>

> Built as a practical hands-on Kubernetes and DevOps engineering training environment.

<br/>

⭐ If this repository is useful for Kubernetes or DevOps learning, consider starring it.

</div>
