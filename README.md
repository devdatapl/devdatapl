### Software Engineer · Cyber Security Engineer · Data Engineering · DevOps · Data Platform

I build and secure data pipelines, AI applications and the platforms they run on.

<a href="#all-repositories"><img src="assets/stack.svg" width="100%" alt="Exploded drawing of 23 repositories as blocks on four plates. From top to bottom: AI and full-stack, data, security, platform. The same repositories are listed below."></a>

The height of a block is the length of its latest build. GitHub Actions measures and [redraws it](scripts/stack.py) every Monday.

## Six to start with

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/devdatapl/einvoice-lens"><img src="assets/einvoice.jpg" alt="Invoice with highlighted mistakes and a list of findings"></a>
<b><a href="https://github.com/devdatapl/einvoice-lens">einvoice-lens</a></b><br>
Opens German e-invoices in the browser, recalculates every amount and explains what is wrong.<br>
<sub>TypeScript, React, Vite</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/devdatapl/docintel"><img src="assets/docintel.jpg" alt="Chat answer with numbered sources next to the cited passage"></a>
<b><a href="https://github.com/devdatapl/docintel">docintel</a></b><br>
Ask questions about company documents and check every answer against its source.<br>
<sub>Python, FastAPI, pgvector, Next.js</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/devdatapl/orbit"><img src="assets/orbit.jpg" alt="Project board with tasks in four columns"></a>
<b><a href="https://github.com/devdatapl/orbit">orbit</a></b><br>
Project management for many organizations at once, with strict tenant separation and a full audit log.<br>
<sub>TypeScript, NestJS, PostgreSQL, Next.js</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/devdatapl/energy-data-lakehouse"><img src="assets/energy.jpg" alt="Dashboard with electricity generation by source and load"></a>
<b><a href="https://github.com/devdatapl/energy-data-lakehouse">energy-data-lakehouse</a></b><br>
German electricity market data, from raw files to a tested price forecast. The picture shows sample data.<br>
<sub>Python, dbt, DuckDB, Dagster</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/devdatapl/experiment-platform"><img src="assets/experiment.jpg" alt="Charts of false positives, statistical power and lost users in simulated experiments"></a>
<b><a href="https://github.com/devdatapl/experiment-platform">experiment-platform</a></b><br>
Looking at an A/B test 20 times raises false alarms from 5% to 25%. This service keeps them at 1.5%.<br>
<sub>Java 21, Kubernetes, Prometheus</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/devdatapl/eu-decoupling-study"><img src="assets/decoupling.jpg" alt="Line chart: EU GDP rises to 195 while CO2 falls to 82 with imports and 70 without"></a>
<b><a href="https://github.com/devdatapl/eu-decoupling-study">eu-decoupling-study</a></b><br>
Has the EU economy grown without more CO₂? A study that anyone can recompute, with real data.<br>
<sub>Python, pandas, SciPy</sub>
</td>
</tr>
</table>

## All repositories

**Data**

- [experiment-platform](https://github.com/devdatapl/experiment-platform): A/B testing service that refuses to answer when the data cannot be trusted
- [energy-data-lakehouse](https://github.com/devdatapl/energy-data-lakehouse): Parquet ingestion, dbt models and tests, Dagster orchestration, Streamlit dashboard
- [emberkv](https://github.com/devdatapl/emberkv): crash-safe key-value store in C and C++20, tested by cutting the power at every disk operation
- [eu-decoupling-study](https://github.com/devdatapl/eu-decoupling-study): reproducible study of EU growth and CO₂ emissions, with tested statistics

**AI and full-stack**

- [docintel](https://github.com/devdatapl/docintel): document search and chat with cited sources, user roles and background ingestion
- [orbit](https://github.com/devdatapl/orbit): multi-tenant project management with permissions, audit log and admin dashboard
- [pr-sentinel](https://github.com/devdatapl/pr-sentinel): GitHub App that reviews pull requests with security rules and an LLM
- [einvoice-lens](https://github.com/devdatapl/einvoice-lens): reads German e-invoices in the browser, recalculates every amount and explains errors
- [alert-triage-agent](https://github.com/devdatapl/alert-triage-agent): LLM agent that investigates security alerts with read-only tools and a labelled evaluation set
- [llmops-inference-gateway](https://github.com/devdatapl/llmops-inference-gateway): LLM gateway with quotas, fallback, cost metrics and evaluation in CI

**Security**

- [netguard](https://github.com/devdatapl/netguard): network intrusion detection engine in C++20, fuzzed in CI
- [leakscan](https://github.com/devdatapl/leakscan): secret scanner in Rust for files, staged changes and the whole git history
- [satcheck](https://github.com/devdatapl/satcheck): verifies Bitcoin transactions and blocks in C++20, in agreement with the Bitcoin Core test vectors
- [detection-as-code](https://github.com/devdatapl/detection-as-code): Sigma detection rules with tests, a Go engine and a Sigma-to-SQL compiler
- [workload-identity-zero-secrets](https://github.com/devdatapl/workload-identity-zero-secrets): cloud access for CI and Kubernetes without stored credentials
- [secure-gitops-platform](https://github.com/devdatapl/secure-gitops-platform): Argo CD platform that only admits signed images

**Platform**

- [cloud-native-service-cicd](https://github.com/devdatapl/cloud-native-service-cicd): service pipeline with tests, scans, SBOM, signing and provenance
- [gitops-kubernetes-platform](https://github.com/devdatapl/gitops-kubernetes-platform): Argo CD, Helm, Gateway API and Kyverno policies, promotion by pull request
- [preview-operator](https://github.com/devdatapl/preview-operator): Kubernetes operator in Go that gives every pull request its own environment
- [observability-otel-stack](https://github.com/devdatapl/observability-otel-stack): OpenTelemetry, SLO burn-rate alerts with unit tests, runbook
- [azure-terraform-platform](https://github.com/devdatapl/azure-terraform-platform): AKS, container registry and Key Vault in Terraform, tested with `terraform test`
- [ansible-linux-provisioning](https://github.com/devdatapl/ansible-linux-provisioning): hardened Linux baseline and k3s
- [aws-landing-zone](https://github.com/devdatapl/aws-landing-zone): multi-account AWS setup with guardrails and an immutable log archive

## Stack

| | |
|---|---|
| Languages | Python, TypeScript, C++, SQL, Bash |
| Data | PostgreSQL, pgvector, DuckDB, dbt, Dagster, Parquet, SQLAlchemy, Drizzle |
| AI | OpenAI API, RAG, LlamaIndex, embeddings, structured outputs, LLM evaluation |
| Backend and web | FastAPI, NestJS, Express, OpenAPI, React, Next.js, Tailwind CSS |
| Platform | Docker, Kubernetes, Argo CD, Helm, Terraform, Ansible, GitHub Actions, AWS, Azure |
| Observability and security | OpenTelemetry, Prometheus, Grafana, Trivy, cosign, Kyverno, workload identity |

Every repository explains its design decisions and runs automated checks in GitHub Actions.
