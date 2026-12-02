<p align="center">
  <img src="assets/banner.svg" alt="Amaan Fysal - AI Engineer - London" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Based_in-London-8b5cf6?style=flat-square&labelColor=2b1a48" alt="Based in London">
  <img src="https://img.shields.io/badge/Focus-AI_Engineering-8b5cf6?style=flat-square&labelColor=2b1a48" alt="Focus: AI Engineering">
  <img src="https://img.shields.io/badge/Mindset-Build_·_Measure_·_Ship-8b5cf6?style=flat-square&labelColor=2b1a48" alt="Mindset: Build, Measure, Ship">
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/amaanfy/"><img src="https://img.shields.io/badge/LinkedIn-Connect-8b5cf6?style=flat-square&logo=linkedin&logoColor=white&labelColor=2b1a48" alt="LinkedIn"></a>
  <a href="https://github.com/AmaanFysal?tab=repositories"><img src="https://img.shields.io/badge/GitHub-Repositories-8b5cf6?style=flat-square&logo=github&logoColor=white&labelColor=2b1a48" alt="GitHub repositories"></a>
</p>

## ✦ About Me

I'm **Amaan Fysal**, an engineer in **London** building **AI systems for UK care homes**: simulations that produce labelled data, sensor models, retrieval over official guidance, and agents that keep working when parts of them fail.

I care about measuring what I build. Each project ships with an evaluation: golden question sets, answer keys from simulated ground truth, or grading against an independent API.

Alongside the AI work I build full-stack web products with **Next.js** and **TypeScript**, deployed on **Vercel**.

## 🛠️ Tech Stack

### Languages

<p>
  <img src="https://skillicons.dev/icons?i=ts,py,js,html,css&theme=dark" alt="TypeScript, Python, JavaScript, HTML, CSS">
</p>

### Frameworks & Infrastructure

<p>
  <img src="https://skillicons.dev/icons?i=nextjs,react,nodejs,fastapi,tailwind,postgres,vercel,docker&theme=dark" alt="Next.js, React, Node.js, FastAPI, Tailwind, PostgreSQL, Vercel, Docker">
</p>

### AI & Agents

`Claude` · `LangGraph` · `RAG` · `pgvector` · `BM25 + dense hybrid search` · `Cross-encoder re-ranking` · `Playwright browser agents` · `LLM-as-judge evals`

### Tools

<p>
  <img src="https://skillicons.dev/icons?i=git,github,vscode,pnpm,vite&theme=dark" alt="Git, GitHub, VS Code, pnpm, Vite">
</p>

## 📂 Featured Projects

<p align="center">
  <a href="https://github.com/AmaanFysal/virtual-care-home"><img src="assets/cards/virtual-care-home.svg" alt="Virtual Care Home" width="49%"></a>
  <a href="https://github.com/AmaanFysal/guide-search-rag"><img src="assets/cards/guide-search-rag.svg" alt="GuideSearch" width="49%"></a>
</p>
<p align="center">
  <a href="https://github.com/AmaanFysal/risk-crew-agents"><img src="assets/cards/risk-crew-agents.svg" alt="RiskCrew" width="49%"></a>
  <a href="https://github.com/AmaanFysal/care-scout-browseragent"><img src="assets/cards/care-scout-browseragent.svg" alt="CareScout" width="49%"></a>
</p>

<details>
<summary><b>✦ Virtual Care Home</b> - features and technical highlights</summary>
<br>

- Six residents, ten staff and twenty-five visitors live through ordinary days on one care home wing.
- Every movement, task, door, window, light and touch is logged with ground truth, every 5 seconds.
- Seeded and replayable: run a year in minutes, then change one thing (short staffing, an outbreak, a cold snap).
- Real hourly London weather; scenario director for falls, wandering and illness at realistic base rates.
- Strict TypeScript, pixel-art live view. [Live demo](https://virtual-care-home.vercel.app/)

</details>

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

### More on GitHub

| Project | What it is |
| --- | --- |
| [virtual-kaiterra-sensor](https://github.com/AmaanFysal/virtual-kaiterra-sensor) | Deterministic virtual air quality monitor with realistic bias, drift, noise and dropouts, plus a Kaiterra-compatible API |
| [rag-core-api](https://github.com/AmaanFysal/rag-core-api) | Multi-tenant RAG API with FastAPI, PostgreSQL + pgvector, auth and rate limiting |

## 🔭 Currently Exploring

`Agent evaluation` · `Browser agents` · `Sensor simulation` · `Indoor air quality modelling` · `Fault-tolerant agent pipelines`
