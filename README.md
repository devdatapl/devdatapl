### Software Engineer · AI & Full-Stack · Data Engineering · DevOps

I build production-minded software end to end: from the database schema and the API to the
UI, the CI pipeline and the container it runs in. Current focus: LLM applications that a team
can trust, with retrieval over company data, validated model output and measurable quality.

**How I work**

- Database → API → UI → tests → CI → container, delivered as one change
- Architecture decisions written down with alternatives and trade-offs (ADRs in every repo)
- AI-assisted development with Claude Code: plan, split into tasks, review every generated line,
  let tests and CI catch what review misses
- Security by default: tenant isolation, least privilege, secrets never in code

**Stack**

| Area | Tools |
|------|-------|
| Languages | Python, TypeScript, SQL, Bash |
| Backend | FastAPI, NestJS, Express, REST, OpenAPI |
| Frontend | React, Next.js, Tailwind CSS, TanStack Query |
| AI / LLM | Claude API, OpenAI API, RAG, LlamaIndex, embeddings, structured outputs, LLM evaluation |
| Data | PostgreSQL, pgvector, Drizzle, SQLAlchemy, Alembic, data modelling |
| DevOps | Docker, GitHub Actions, Kubernetes, Terraform, AWS, Azure |

#### Projects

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

Every repository has a README with architecture diagrams, a section *Architecture Decisions*,
Docker setup, `.env.example`, API documentation, unit and integration tests and GitHub Actions.
