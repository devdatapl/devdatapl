### Software Engineer · Data Engineering · DevOps · Data Platform


**Stack**

| Area | Tools |
|------|-------|
| Languages | Python, TypeScript, SQL, Bash |
| Backend | FastAPI, NestJS, Express, REST, OpenAPI |
| Frontend | React, Next.js, Tailwind CSS, TanStack Query |
| AI / LLM | OpenAI API, RAG, LlamaIndex, embeddings, structured outputs, LLM evaluation |
| Data | PostgreSQL, pgvector, Drizzle, SQLAlchemy, Alembic, data modelling |
| DevOps | Docker, GitHub Actions, Kubernetes, Terraform, AWS, Azure |

#### Projects: AI and full-stack

| Repository | What it shows |
|------------|---------------|
| [docintel](https://github.com/golvoaz/docintel) | RAG platform for enterprise documents: upload PDF/DOCX/TXT, chunking, embeddings in PostgreSQL + pgvector, chat with cited sources, RBAC. FastAPI · Next.js · Claude/OpenAI |
| [orbit](https://github.com/golvoaz/orbit) | Multi-tenant project management: organizations, teams, projects, tasks, permission-based RBAC, transactional audit log, admin dashboard. NestJS · Drizzle · PostgreSQL · Next.js |
| [pr-sentinel](https://github.com/golvoaz/pr-sentinel) | AI code review GitHub App: signed webhooks, security rules, LLM review with validated inline comments, check runs, evaluation set in CI. TypeScript |

```mermaid
flowchart LR
    D[docintel<br/>RAG · pgvector] --- O[orbit<br/>multi-tenant SaaS core]
    O --- P[pr-sentinel<br/>AI code review]
    P -. reviews .-> D
    P -. reviews .-> O
```


#### Projects: DevOps and platform

One connected platform in seven repositories: a service is built and signed in CI, deployed by
Argo CD to Kubernetes on infrastructure created with Terraform, monitored with OpenTelemetry,
and runs without long-lived secrets.

| Repository | What it shows |
|------------|---------------|
| [cloud-native-service-cicd](https://github.com/golvoaz/cloud-native-service-cicd) | CI/CD with tests, Trivy, SBOM, keyless cosign signing, SLSA provenance |
| [azure-terraform-platform](https://github.com/golvoaz/azure-terraform-platform) | AKS, ACR, Key Vault in Terraform; OIDC pipeline, guardrails with `terraform test` |
| [gitops-kubernetes-platform](https://github.com/golvoaz/gitops-kubernetes-platform) | Argo CD, Helm, Gateway API, Kyverno policies, signature verification, promotion by PR |
| [observability-otel-stack](https://github.com/golvoaz/observability-otel-stack) | OpenTelemetry Collector, SLO burn-rate alerts with unit tests, runbook, Datadog overlay |
| [ansible-linux-provisioning](https://github.com/golvoaz/ansible-linux-provisioning) | Hardened Linux baseline and k3s, Molecule idempotence tests |
| [llmops-inference-gateway](https://github.com/golvoaz/llmops-inference-gateway) | LLM gateway: quotas, fallback, token/cost metrics, golden-set evaluation in CI |
| [workload-identity-zero-secrets](https://github.com/golvoaz/workload-identity-zero-secrets) | GitHub OIDC and AKS workload identity, machine identity inventory |

```mermaid
flowchart LR
    A[service CI<br/>build · scan · sign] --> B[GitOps repo<br/>Argo CD]
    C[Terraform<br/>AKS · ACR · Key Vault] --> B
    B --> D[Kubernetes<br/>Kyverno · Gateway API]
    D --> E[OTel · Prometheus<br/>SLO alerts]
    F[OIDC / workload identity] -.-> A & C & D
```

Every repository has a README with architecture diagrams, a section *Architecture Decisions*,
Docker setup, `.env.example`, API documentation, unit and integration tests and GitHub Actions.
