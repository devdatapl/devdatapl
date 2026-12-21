### Software Engineer · Data Engineering · DevOps · Data Platform


**Stack**

| Area | Tools |
|------|-------|
| Languages | Python, TypeScript, C++, SQL, Bash |
| Backend | FastAPI, NestJS, Express, REST, OpenAPI |
| Frontend | React, Next.js, Tailwind CSS, TanStack Query |
| AI / LLM | OpenAI API, RAG, LlamaIndex, embeddings, structured outputs, LLM evaluation |
| Data | PostgreSQL, pgvector, DuckDB, dbt, Dagster, Parquet, SQLAlchemy, Drizzle, data modelling |
| DevOps | Docker, GitHub Actions, Kubernetes, Argo CD, Helm, Terraform, Ansible, AWS, Azure |
| Observability & security | OpenTelemetry, Prometheus, Grafana, Trivy, cosign, Kyverno, OIDC workload identity |
| Systems | C++20, CMake, sanitizers (ASan/UBSan), libFuzzer, network protocols |

#### Projects: AI and full-stack

| Repository | What it shows |
|------------|---------------|
| [docintel](https://github.com/devdatapl/docintel) | RAG platform for enterprise documents: upload PDF/DOCX/TXT, chunking, embeddings in PostgreSQL + pgvector, chat with cited sources, RBAC. FastAPI · Next.js · LLM APIs |
| [orbit](https://github.com/devdatapl/orbit) | Multi-tenant project management: organizations, teams, projects, tasks, permission-based RBAC, transactional audit log, admin dashboard. NestJS · Drizzle · PostgreSQL · Next.js |
| [pr-sentinel](https://github.com/devdatapl/pr-sentinel) | AI code review GitHub App: signed webhooks, security rules, LLM review with validated inline comments, check runs, evaluation set in CI. TypeScript |

```mermaid
flowchart LR
    D[docintel<br/>RAG · pgvector] --- O[orbit<br/>multi-tenant SaaS core]
    O --- P[pr-sentinel<br/>AI code review]
    P -. reviews .-> D
    P -. reviews .-> O
```


#### Projects: data, security and systems

| Repository | What it shows |
|------------|---------------|
| [experiment-platform](https://github.com/devdatapl/experiment-platform) | A/B testing service in Java 21: deterministic assignment, CUPED, sample ratio mismatch checks and sequential testing, validated by simulating thousands of experiments; Kubernetes and Prometheus ready |
| [energy-data-lakehouse](https://github.com/devdatapl/energy-data-lakehouse) | Batch data platform on open German electricity-market data (SMARD): Parquet ingestion, dbt + DuckDB transformations and tests, Dagster orchestration, backtested day-ahead price model, Streamlit dashboard |
| [netguard](https://github.com/devdatapl/netguard) | Network intrusion detection engine in C++20: hand-written packet decoders, Snort-compatible rules with Aho-Corasick prefilter, flow tracking, EVE JSON alerts; sanitizers and libFuzzer in CI |
| [alert-triage-agent](https://github.com/devdatapl/alert-triage-agent) | LLM agent for tier-2 triage of IDS alerts (e.g. from netguard): read-only tools, schema-validated verdicts, prompt-injection guardrails, labelled eval set vs. rule baseline |
| [secure-gitops-platform](https://github.com/devdatapl/secure-gitops-platform) | Kubernetes platform end to end: Argo CD, supply-chain security (SBOM, keyless signing, admission checks), SLO alerting, Azure without static secrets |
| [preview-operator](https://github.com/devdatapl/preview-operator) | Kubernetes operator in Go: one isolated preview environment per pull request (namespace, quota, network policy, hardened workload, ingress) with TTL cleanup |
| [leakscan](https://github.com/devdatapl/leakscan) | Secret scanner in Rust for working trees, git history and staged changes; never prints secrets; JSON and SARIF for GitHub code scanning |
| [detection-as-code](https://github.com/devdatapl/detection-as-code) | Sigma detection rules with labelled tests and MITRE ATT&CK mapping, Go detection engine, Sigma-to-SQL compiler verified by differential testing |
| [aws-landing-zone](https://github.com/devdatapl/aws-landing-zone) | Multi-account AWS landing zone in Terraform: Organizations, SCP guardrails, immutable log archive, CloudTrail, GuardDuty, Security Hub |

#### Projects: DevOps and platform

One connected platform in seven repositories: a service is built and signed in CI, deployed by
Argo CD to Kubernetes on infrastructure created with Terraform, monitored with OpenTelemetry,
and runs without long-lived secrets.

| Repository | What it shows |
|------------|---------------|
| [cloud-native-service-cicd](https://github.com/devdatapl/cloud-native-service-cicd) | CI/CD with tests, Trivy, SBOM, keyless cosign signing, SLSA provenance |
| [azure-terraform-platform](https://github.com/devdatapl/azure-terraform-platform) | AKS, ACR, Key Vault in Terraform; OIDC pipeline, guardrails with `terraform test` |
| [gitops-kubernetes-platform](https://github.com/devdatapl/gitops-kubernetes-platform) | Argo CD, Helm, Gateway API, Kyverno policies, signature verification, promotion by PR |
| [observability-otel-stack](https://github.com/devdatapl/observability-otel-stack) | OpenTelemetry Collector, SLO burn-rate alerts with unit tests, runbook, Datadog overlay |
| [ansible-linux-provisioning](https://github.com/devdatapl/ansible-linux-provisioning) | Hardened Linux baseline and k3s, Molecule idempotence tests |
| [llmops-inference-gateway](https://github.com/devdatapl/llmops-inference-gateway) | LLM gateway: quotas, fallback, token/cost metrics, golden-set evaluation in CI |
| [workload-identity-zero-secrets](https://github.com/devdatapl/workload-identity-zero-secrets) | GitHub OIDC and AKS workload identity, machine identity inventory |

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
