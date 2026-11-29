# Adaptive Backend, Distributed Systems & Reliability Architecture

A token-dense, high-signal operational matrix for backend engineering, distributed systems, and cloud infrastructure.

> **Adaptive Loading Rule:** *Jis project me jis cheez ki zaroorat ho, sirf wahi load aur apply karo — baaki sab ko drop karo.* Never load distributed orchestration or Kubernetes into a simple CLI, and never skip idempotency or timeouts in a payment service.

---

## 1. Project-Adaptive Routing Filter

Before applying backend patterns, match the active task to its smallest sufficient profile:

```text
TASK SCOPE
  ├── [Profile A: CLI / Script / Worker] ──────► Timeouts, Retries, Idempotency, Secrets, Logs
  ├── [Profile B: Standard Web API / SaaS] ────► Rate Limiting, Indexing, Caching, Pooling, JWT/Auth, Migrations
  ├── [Profile C: Event / Real-time Service] ──► Queues, Pub/Sub, DLQ, Backpressure, WebSockets/SSE, Consumer Idempotency
  └── [Profile D: Distributed Cloud System] ──► Priority 1–5 Full Matrix (K8s, Saga, Locks, Tracing, Multi-Region)
```

---

## Priority 1: Reliability & Fault Tolerance (Core Invariant)

Apply whenever a service handles network I/O, database queries, or external APIs.

| Area | Concept | Staff Engineer Operational Rule |
| :--- | :--- | :--- |
| **Traffic Control** | **Rate Limiting** | Use Token Bucket or Leaky Bucket (Redis `INCR` + `EXPIRE` or sliding-window log). Always return `429 Too Many Requests` with `Retry-After` header. |
| **Resilience** | **Timeouts** | Never perform unbounded network I/O. Define explicit connection ($2\text{s}$) and read/write ($5\text{s}$) timeouts on every HTTP/DB client. |
| **Resilience** | **Retries** | Only retry transient, idempotent operations (network blips, HTTP 502/503/504). Never retry 4xx client errors. |
| **Resilience** | **Exponential Backoff** | Backoff interval: $t = \min(t_{\max}, t_{\text{base}} \times 2^{\text{attempt}}) \pm \text{jitter}$. Full jitter is mandatory to prevent thundering herds. |
| **Resilience** | **Circuit Breakers** | Trip to `OPEN` state after $N$ consecutive failures. Fail fast immediately without hitting downstream; test recovery via `HALF-OPEN`. |
| **Data Safety** | **Idempotency** | Enforce unique `Idempotency-Key` headers on mutating requests (`POST`/`PATCH`). Store key in Redis/DB with atomic `SETNX` + TTL. |
| **Data Safety** | **Dead Letter Queue (DLQ)** | Poison-pill messages that fail max retries must route to a DLQ with error context; never discard unprocessable events silently. |
| **Database** | **Indexing & Query Opt** | Index foreign keys and `WHERE`/`ORDER BY` columns. Use compound indexes following the Leftmost Prefix rule. Eliminate `SELECT *`. |
| **Database** | **Connection Pooling** | Cap pool size to prevent database thread starvation: $\text{Pool Size} = (\text{CPU Cores} \times 2) + \text{Disk Spindle Count}$. |
| **Data Safety** | **Backups & Recovery** | Automated daily snapshots + continuous WAL archiving. Enforce Point-In-Time Recovery (PITR) and schedule quarterly restore drills. |
| **Observability** | **Monitoring & Alerting** | Define golden signals: Latency, Traffic, Errors, Saturation. Alert on high-symptom SLO burns (error rate > 1%), not on noise. |

---

## Priority 2: Scalability & Data Architecture

Apply when query volume, user concurrency, or dataset size expands beyond single-node capacity.

| Area | Concept | Staff Engineer Operational Rule |
| :--- | :--- | :--- |
| **Caching** | **Multi-Tier Caching** | L1 In-Memory (Go Cache / Caffeine) for microsecond reads; L2 Distributed (Redis/Memcached) for shared state. |
| **Caching** | **Cache Invalidation** | Prefer Cache-Aside (`Read-Through`). Invalidate on write via event/hook; set TTLs on every key as safety backstop against stale data. |
| **Traffic Routing**| **Load Balancing & Reverse Proxy** | Layer 4 (TCP/UDP) for raw throughput; Layer 7 (Nginx, Envoy, Traefik) for SSL termination, path routing, and gRPC multiplexing. |
| **Scale** | **Horizontal Scaling & Autoscaling** | Design stateless services. Scale on CPU/Memory and queue lag metrics with defined cooldown periods to avoid thrashing. |
| **Edge Delivery** | **CDN & Edge Caching** | Offload static assets and cacheable GET responses to edge points of presence (Cloudflare/Fastly). Use `Cache-Control: public, s-maxage=...`. |
| **Asynchronous** | **Message Queues & Pub/Sub** | Decouple sync workflows. Use Kafka / RabbitMQ / SQS for background jobs, email sending, webhooks, and billing processing. |
| **Data Scaling** | **Read Replicas & Sharding**| Route read-heavy queries to async read replicas (handle replication lag). Shard horizontally by consistent hash key (e.g. `tenant_id`). |
| **Concurrency** | **Backpressure** | Flow control: slow down upstream producers when downstream consumers approach queue saturation to prevent OOM crashes. |

---

## Priority 3: Security & Identity Defense

Mandatory for any system exposing endpoints, handling user data, or storing credentials.

| Area | Concept | Staff Engineer Operational Rule |
| :--- | :--- | :--- |
| **Access Control** | **IAM & Least Privilege** | Grant minimum required permissions per role/service account. No wildcard `*` permissions in cloud policies. |
| **Credentials** | **Secrets Management** | Never commit `.env` or credentials. Inject secrets via environment variables from Vault, AWS Secrets Manager, or Doppler. |
| **Authentication**| **OAuth & JWT Rotation** | Issue short-lived access tokens ($15\text{m}$) and long-lived refresh tokens with rotation and revocation family detection. |
| **Encryption** | **TLS & Encryption at Rest**| Force TLS 1.3 in transit. Use AES-256 for data at rest (DB tables, backups, disk volumes). Enforce HSTS headers. |
| **Perimeter** | **WAF & DDoS Protection** | Filter malicious bot traffic, rate limit by IP/fingerprint, and block known CVE signatures at the gateway layer. |
| **App Security** | **Injection & XSS Defense** | Parameterized queries / ORMs strictly mandatory (Zero raw SQL concat). Sanitize HTML output with DOMPurify; set strict CSP headers. |
| **App Security** | **CSRF & CORS** | SameSite cookies (`SameSite=Lax` or `Strict`) + anti-CSRF tokens for session cookies. Whitelist exact origins; never `Access-Control-Allow-Origin: *` with credentials. |
| **App Security** | **SSRF Defense** | Validate and whitelist outgoing HTTP URLs. Block internal metadata IP ranges (`169.254.169.254`, `10.0.0.0/8`, `127.0.0.1`). |

---

## Priority 4: Delivery, Infrastructure & Operations

Enforces continuous integration, reproducible deployments, and zero-downtime releases.

| Area | Concept | Staff Engineer Operational Rule |
| :--- | :--- | :--- |
| **Pipelines** | **CI/CD & Build Caching** | Automated lint $\to$ test $\to$ security scan $\to$ container build. Cache dependencies and Docker layers to keep PR validation under 5 minutes. |
| **Packaging** | **Docker Containers** | Multi-stage builds for minimal image size. Run containers as non-root users. Pin base image SHA digests. |
| **Orchestration**| **Kubernetes & Helm** | Define explicit resource `requests` and `limits`. Separate configuration via `ConfigMaps` and `Secrets`. Package via Helm charts. |
| **Reliability** | **Liveness & Readiness Probes** | `livenessProbe`: restarts deadlocked pods. `readinessProbe`: routes traffic only when DB connection pool and caches are ready. |
| **Deployments** | **Blue-Green & Canary** | Route 5% traffic to canary deployment, monitor error rates and latency, auto-rollback if SLO thresholds degrade. |
| **Infrastructure**| **Infrastructure as Code (Terraform)**| Store cloud infrastructure in version control. State files locked in remote S3/GCS with DynamoDB state locking. |
| **Operations** | **Incidents & Postmortems**| Blameless postmortems with 5 Whys, timeline reconstruction, root cause analysis, and tracked preventive action items. |

---

## Priority 5: Advanced Distributed Architecture

Apply to mission-critical multi-service ecosystems, high-throughput microservices, and geo-distributed databases.

| Area | Concept | Staff Engineer Operational Rule |
| :--- | :--- | :--- |
| **Transactions** | **Saga Pattern** | For cross-service transactions, replace 2-Phase Commit (2PC) with Orchestrated or Choreographed Sagas and compensating transactions. |
| **Consistency** | **CAP & PACELC Trade-offs**| Explicitly declare trade-off: AP (High Availability + Eventual Consistency) vs CP (Strong Consistency + Partition Risk). |
| **Concurrency** | **Optimistic vs Pessimistic Locks**| Optimistic Locking (`version` column check) for low contention; Pessimistic (`SELECT FOR UPDATE`) or Redis Redlock for critical sections. |
| **Coordination** | **Leader Election & Consensus**| Rely on Raft or Paxos via Etcd / Zookeeper / Consul for distributed consensus; never write custom split-brain election logic. |
| **Geo-Scale** | **Multi-Region & Failover** | Active-Active or Active-Passive with automated DNS health checks (Route53 / Cloudflare). Account for cross-region replication lag. |
| **Chaos** | **Chaos Engineering** | Regularly inject random network latency, packet loss, and pod termination (Chaos Mesh / Litmus) to verify auto-healing. |
| **Performance** | **P99 & Tail Latency** | Profile latency distributions; optimize tail latency by isolating noisy neighbors, eliminating thread contention, and caching hot keys. |
| **Protocols** | **gRPC, WebSockets & SSE** | Use gRPC (HTTP/2 + Protobuf) for low-latency internal microservices; WebSockets for duplex real-time; SSE for one-way event streaming. |

---

## Implementation Checklist by Project Scope

1. **Building a Small API / Tool?**
   - [ ] Explicit timeouts on all HTTP/DB clients.
   - [ ] Retries with exponential backoff and jitter.
   - [ ] Environment variable secret management.
   - [ ] Parameterized database queries.
2. **Building a Production SaaS / Web App?**
   - [ ] Rate limiting on public and auth endpoints.
   - [ ] Proper database indexes on foreign keys and filter fields.
   - [ ] Connection pooling with bounded limits.
   - [ ] Redis caching with explicit TTLs.
   - [ ] Multi-stage Docker build with non-root user.
   - [ ] Health and readiness endpoints.
3. **Building an Enterprise / Multi-Service System?**
   - [ ] Distributed tracing with trace-ID propagation.
   - [ ] Idempotency keys on mutating cross-service events.
   - [ ] Dead letter queues for failed background messages.
   - [ ] Canary or rolling deployment with automated rollback.
   - [ ] WAF, strict CORS, and security headers.
