# Hi, I'm Piyush Upadhyay 👋

**Software Development Engineer | Full Stack AI Engineer**

I build intelligent applications, scalable backend systems, and production-grade AI infrastructure.

With 4 years of engineering experience, I work at the intersection of distributed systems, full stack development, and agentic AI. I connect large language models with real-world data, enterprise services, and business workflows.

I enjoy solving complex engineering problems, understanding why systems fail, and building solutions that remain reliable at scale.

[![Piyush Upadhyay · Software engineer · Explore my interactive portfolio](https://raw.githubusercontent.com/piyushu69/piyushu69/main/portfolio.png)](https://piyushu69.github.io/)

## Professional Experience

### [Nirvana Solutions · Software Engineer](https://piyushu69.github.io/#experience)
*August 2023 – Present · Gurugram, India*

- Built **60 MCP tools** connecting ChatGPT and Claude to NirvanaOne and Snowflake. I used role checks and isolated workspace context to protect tenant data.
- Co-designed and built **8+ .NET microservices** for trading, positions, compliance and real-time P&L. I improved SQL Server query performance by **30%** and streamed live updates to React dashboards through SignalR.
- Combined pgvector retrieval and live APIs in a trading assistant, and deployed Python agents for client processing and end-of-day checks.
- **[FIX Gateway](https://piyushu69.github.io/#fix)** — I built a Java and Spring Boot gateway with separate services for broker execution processing, compliance checks and reconciliation.

**Software Developer Intern · Nirvana Solutions** · January – June 2023

I built a T+1 trade reconciliation module and improved React and Power BI reports.

## Personal Projects

- **[CareerPilot](https://piyushu69.github.io/#careerpilot)** — My private macOS app ranks job openings, prepares tailored résumés and helps fill forms. I review each application before submission.
- **[Approval Ledger](https://github.com/piyushu69/approval-ledger)** — I test what happens when 32 requests compete to approve the same decision.
- **[Evidence Search](https://github.com/piyushu69/evidence-search)** — I compare search results and measure when the system should decline to answer.
- **[Iris Serve](https://github.com/piyushu69/iris-serve)** — I serve a classifier through FastAPI and inspect its errors on held-out samples.

## What I Work On

- **Agentic AI & MCP** — Tool calling, multi-agent systems, context management, and enterprise AI integrations.
- **Backend & Distributed Systems** — Microservices, event-driven architecture, caching, concurrency, and fault tolerance.
- **RAG & LLM Applications** — Hybrid search, vector databases, retrieval pipelines, evaluation, and orchestration.
- **Full Stack Engineering** — Real-time dashboards, scalable APIs, and enterprise applications.
- **Workflow Automation** — Intelligent agents that automate complex business processes.

## Technical Stack

| Domain              | Technologies                                        |
| ------------------- | --------------------------------------------------- |
| Languages | C#, Python, Java, TypeScript, JavaScript, SQL |
| AI & agents | MCP, FastMCP, LangChain, LangGraph, LLM orchestration, multi-agent systems, tool calling, OpenAI, Claude |
| RAG & search | RAG, hybrid search, vector embeddings, reranking, pgvector, Qdrant |
| AI evaluation | LangSmith, Langfuse, RAGAS, structured outputs, prompt engineering |
| Backend & APIs | .NET 8/9/10, ASP.NET Core, Spring Boot, FastAPI, Entity Framework Core, REST APIs, GraphQL, YARP, SignalR |
| Frontend | React, AG Grid, HTML, CSS, JavaScript |
| System design | Distributed systems, microservices, event-driven architecture, multi-tenancy, HLD/LLD |
| Data & messaging | PostgreSQL, SQL Server, Snowflake, MongoDB, Kafka, RabbitMQ, Redis, Garnet, FIX |
| Cloud & DevOps | Azure, Docker, Kubernetes, Azure DevOps, CI/CD, Git, OpenTelemetry |
| Security | OAuth 2.0, Entra ID, JWT, RBAC, RLS, OBO token exchange, OWASP |

## Achievements & Open Source Contributions

### [micrograd — PR #138](https://github.com/karpathy/micrograd/pull/138)

**Iterator consumption and neural network correctness**

I found that neurons with identical weights produced different outputs when they shared the same input iterator. The first neuron consumed values that the others still needed.

I proposed a fix that reuses the required inputs across neurons and leaves the remaining iterator values untouched.

I added a [regression test](https://github.com/piyushu69/micrograd/blob/fix/layer-iterator-input/test/test_nn.py) covering three cases.

- Forward-pass output consistency.
- Input gradient correctness.
- Preservation of unused iterator values.

### [AgentsSwarm — PR #10](https://github.com/Adi-3108/AgentsSwarm/pull/10)

**Agent approval gates and state-transition reliability**

I identified a dependency injection issue that prevented the approval test from reaching the intended route logic.

I updated the [test implementation](https://github.com/piyushu69/AgentsSwarm/blob/workstream/4a-approval-test/backend/tests/unit/test_m4_approval_gate.py) to check three outcomes for repeated approval requests.

- The route returns HTTP 400.
- The approval gate stays closed.
- No event bus is created.

## Engineering Philosophy

- Reproduce the failure before attempting the fix.
- Design for failure as well as the happy path.
- Treat security and tenant isolation as architectural requirements.
- Measure performance instead of assuming it.
- Write regression tests that prevent problems from returning.
- Keep systems simple, maintainable, and observable.

## Currently Exploring

- Production-grade agentic architectures
- AI evaluation and observability
- Distributed agent orchestration
- Context and memory management
- LLM inference and performance optimization
- Reliable, secure AI-native applications

## Let's Connect

[LinkedIn](https://www.linkedin.com/in/piyush-kumar-upadhyay-96a988225) · [GitHub](https://github.com/piyushu69) · [Interactive portfolio](https://piyushu69.github.io/)

---

*Build intelligent systems. Engineer for reliability. Keep learning.*
