<p align="center">
  <img src="assets/hero.webp" alt="Amaan Fysal - AI Engineer - London" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Based_in-London-8a6a42?style=flat-square&labelColor=231b12" alt="Based in London">
  <img src="https://img.shields.io/badge/Focus-AI_Engineering-8a6a42?style=flat-square&labelColor=231b12" alt="Focus: AI Engineering">
  <img src="https://img.shields.io/badge/Now-AI_%26_Technology_Lead-8a6a42?style=flat-square&labelColor=231b12" alt="Now: AI and Technology Lead">
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/amaanfy/"><img src="https://img.shields.io/badge/LinkedIn-Connect-8a6a42?style=flat-square&logo=linkedin&logoColor=white&labelColor=231b12" alt="LinkedIn"></a>
  <a href="https://github.com/AmaanFysal?tab=repositories"><img src="https://img.shields.io/badge/GitHub-Repositories-8a6a42?style=flat-square&logo=github&logoColor=white&labelColor=231b12" alt="GitHub repositories"></a>
</p>

## ✦ About Me

I'm **Amaan Fysal**, an AI engineer in **London** who takes AI from idea to production. I've been the first technical hire at a startup, founded and run my own SaaS, and shipped AI features for clients, usually owning the whole stack from data and infrastructure to the model and the interface.

I care about AI that holds up in real use: answers that cite their sources, agents that recover when a step fails, and evaluations that check the work against something independent.

Before tech I was a graphic designer, and I still bring a creative eye and close attention to detail to everything I build. First Class BSc in Computing with AI, Northumbria University London.

## 💼 Experience

| Role | Company | When |
| --- | --- | --- |
| **AI and Technology Lead** | Sterilised Air Solutions | 2025 to present |
| **Founder** | Evntly | 2026 to present |
| **AI Engineer** (contract) | CIRQL | 2026 |
| **AI Product Developer** | Vantage Forward (remote, Australia) | 2024 to 2025 |

<details>
<summary><b>✦ Sterilised Air Solutions</b> - AI and Technology Lead</summary>
<br>

- Leading **Air Intelligence**, a suite of six AI products on live air data, each tied to a business outcome for care homes: occupancy, agency staffing costs and regulatory reporting.
- Designed the platform end to end: sensors, IoT ingestion, an S3 data lake, ML risk scoring and live dashboards, now being built on AWS.
- Joined as AI consultant, then moved into the lead role. Also built and shipped the company website.

</details>

<details>
<summary><b>✦ Evntly</b> - Founder</summary>
<br>

- Turned an internal venue tool into a multi-tenant SaaS with a Claude agent that runs a venue's live event calendar through tool calls.
- Org-scoped multi-tenancy, JWT auth, role-based access and Stripe billing. In production with a London hospitality group.

</details>

<details>
<summary><b>✦ CIRQL</b> - AI Engineer (contract)</summary>
<br>

- Replaced the app's streaming provider with a LiveKit stack using scoped access tokens, enabling local end-to-end testing and roughly 10x faster development and test cycles.
- Built AI moderation for live video and audio using vision models and Whisper.

</details>

<details>
<summary><b>✦ Vantage Forward</b> - AI Product Developer</summary>
<br>

- Built LLM agents and integrations on Azure AI Foundry, Copilot Studio and Azure Functions to automate internal workflows.

</details>

## 🛠️ Tech Stack

### Languages

<p>
  <img src="https://skillicons.dev/icons?i=ts,py,js&theme=dark" alt="TypeScript, Python, JavaScript">
</p>

### Frameworks & Infrastructure

<p>
  <img src="https://skillicons.dev/icons?i=nextjs,react,nodejs,fastapi,tailwind,postgres,aws,vercel,docker&theme=dark" alt="Next.js, React, Node.js, FastAPI, Tailwind, PostgreSQL, AWS, Vercel, Docker">
</p>

`React Native` · `Zustand` · `Fastify` · `SQLAlchemy` · `Supabase` · `Streamlit` · `LiveKit` · `Stripe` · `PixiJS`

### AI & Agents

`Claude API` · `LangGraph` · `RAG` · `pgvector` · `BM25 + dense hybrid search` · `Cross-encoder re-ranking` · `Playwright browser agents` · `LLM-as-judge evals` · `Whisper` · `Transformers from scratch`

### Machine Learning

`scikit-learn` · `LightGBM` · `PyMC (Bayesian modelling)` · `pandas` · `NumPy`

### Cloud

**AWS:** `SageMaker` · `Lambda` · `Aurora PostgreSQL` · `S3` · `IoT Core`  
**Azure:** `AI Foundry` · `Azure Functions` · `Copilot Studio`

### Tools

<p>
  <img src="https://skillicons.dev/icons?i=git,github,vscode,pnpm,vite&theme=dark" alt="Git, GitHub, VS Code, pnpm, Vite">
</p>

`Claude Code (parallel agents with Conductor and git worktrees)` · `uv` · `Vitest` · `pytest`

## 📂 Side Projects

Built in my own time on public data and simulations, each with its own evaluation. I also trained a small transformer language model from scratch to understand the models I build on.

<p align="center">
  <a href="https://github.com/AmaanFysal/guide-search-rag"><img src="assets/cards/guide-search-rag.svg" alt="GuideSearch" width="49%"></a>
  <a href="https://github.com/AmaanFysal/risk-crew-agents"><img src="assets/cards/risk-crew-agents.svg" alt="RiskCrew" width="49%"></a>
</p>
<p align="center">
  <a href="https://github.com/AmaanFysal/care-scout-browseragent"><img src="assets/cards/care-scout-browseragent.svg" alt="CareScout" width="49%"></a>
  <a href="https://github.com/AmaanFysal/virtual-care-home"><img src="assets/cards/virtual-care-home.svg" alt="Virtual Care Home" width="49%"></a>
</p>

<details>
<summary><b>✦ GuideSearch</b> - features and technical highlights</summary>
<br>

- Question answering over 28 pages of UKHSA, DHSC, HSE and CQC guidance, citing every statement.
- Section chunking, hybrid dense + BM25 retrieval, indexed headers and a cross-encoder re-ranker.
- Recall@5 of 0.931 on a 50-question golden set; 8 of 8 out-of-scope questions declined.
- Every design choice measured and written up in the repo's decisions log and wiki.

</details>

<details>
<summary><b>✦ RiskCrew</b> - features and technical highlights</summary>
<br>

- LangGraph pipeline: planner, parallel workers, writer and a Claude judge that sends weak sections back.
- Fault injection on any worker: timeouts, retries with backoff, fallbacks, declared gaps, checkpoint resume.
- All twelve fault runs in the recovery eval still produce a report.
- A code check enforces that every figure appears in the tool result it cites.

</details>

<details>
<summary><b>✦ CareScout</b> - features and technical highlights</summary>
<br>

- Takes a plain-English goal and drives the CQC "Find care services" site to search, filter and open profiles.
- Returns structured JSON, graded against the CQC Syndication API, which the agent never uses.
- Every run saved step by step with screenshots; Streamlit app for run, replay and eval.

</details>

<details>
<summary><b>✦ Virtual Care Home</b> - features and technical highlights</summary>
<br>

- Six residents, ten staff and twenty-five visitors live through ordinary days on one care home wing.
- Every movement, task, door, window, light and touch is logged with ground truth, every 5 seconds.
- Seeded and replayable: run a year in minutes, then change one thing (short staffing, an outbreak, a cold snap).
- Real hourly London weather; scenario director for falls, wandering and illness at realistic base rates.
- Strict TypeScript, pixel-art live view. [Live demo](https://virtual-care-home.vercel.app/)

</details>

### More on GitHub

| Project | What it is |
| --- | --- |
| [virtual-kaiterra-sensor](https://github.com/AmaanFysal/virtual-kaiterra-sensor) | Deterministic virtual air quality monitor with realistic bias, drift, noise and dropouts, plus a Kaiterra-compatible API |
| [rag-core-api](https://github.com/AmaanFysal/rag-core-api) | Multi-tenant RAG API with FastAPI, PostgreSQL + pgvector, auth and rate limiting |

## 🔭 Currently Working On

`IoT data pipelines on AWS` · `Indoor air quality modelling` · `AWS ML Engineer Associate` · `Agent evaluation`
