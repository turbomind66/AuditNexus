<div align="center">

# AuditNexus

**AI-Powered Audit Intelligence Platform**

> Turn scattered ledgers, contracts and system exports into review-ready audit working papers, reports and conclusions.

[![Version](https://img.shields.io/badge/version-V6.3-blue.svg)](https://github.com/turbomind66/AuditNexus)

[Website](https://turbomind66.github.io/AuditNexus/) · [Capabilities](#capabilities) · [Screenshots](#screenshots) · [Contact](#contact)

[中文](README.md) · **English**

</div>

---

Auditors work with dozens of ledgers, thousands of transaction rows and a fixed reporting format.

AuditNexus brings this repetitive work into one standard pipeline:

**Upload → Automated review → Human confirmation → Output**, with every step traceable and reproducible.

The platform supports the day-to-day work of multiple audit projects.

---

## Capabilities

**01 / ANALYSIS** — Financial & Operational Analysis

Aggregate financial and operational data by entity and generate structured analysis sheets in one click.

**02 / WORKING PAPER** — Audit Working Papers

Review item by item and generate sign-ready Word working papers from unified templates.

**03 / HANDOVER** — Handover Review

Check handover materials and intercompany balances, and output discrepancy lists.

**04 / REPORT** — Audit Report Generation

Generate audit reports in batch by entity, with explicit traces for missing data sources.

**05 / REVIEW** — Findings · Evaluation · Recommendations

Produce findings, evaluations and recommendations, editable line by line and injected into reports automatically.

**06 / INTERVIEW** — AI Interview

Interview subjects via dedicated links, with automatic note-taking and resume support.

**07 / AGENT** — Audit Agent

Describe an audit intent in one sentence; the agent breaks it into tasks and orchestrates the analysis.

**08 / KNOWLEDGE** — Knowledge Base

Centralize policies, templates and cases as traceable references for intelligent analysis.

**09 / API** — Open API

Modular endpoints with authentication, rate limiting, async tasks and result downloads.

> Capabilities are configurable per actual business needs; the above is a general abstraction.

---

## Design Principles

- **Isolated compute** — Heavy computation runs in separate subprocesses; a single bad file cannot bring down the whole system.
- **Traceable results** — Results cite their sources; missing data is explicitly marked, never fabricated.
- **Human in the loop** — AI prepares drafts, auditors make the judgment; every generated item is editable.
- **Intranet friendly** — Zero external front-end dependencies; deployable in isolated networks.
- **Batch by design** — Entities, periods and data dates are driven by a task list.

---

## Architecture

```mermaid
flowchart LR
    U["Browser / Interviewee / External app"] --> W["Web service"]
    U --> A["Open API · key auth"]
    U --> I["Interview entry · token link"]
    W --> Q["Task scheduling · concurrency gate"]
    A --> Q
    Q --> P["Subprocesses · analysis / report / generation"]
    P --> S[("Data store · accounts / metrics / drafts")]
    P --> F["Outputs · Excel / Word / zip"]
```

Python 3.11 · Flask / gunicorn · pandas / openpyxl · python-docx · SQLite · vanilla HTML/CSS/JS · OpenAI-compatible model API · Docker Compose

---

## Screenshots

Click an image to enlarge it. Full gallery on the [website](https://turbomind66.github.io/AuditNexus/).

**Home**

![Home](assets/screenshots/01-home.png)

**Data screen** ([interactive demo](https://turbomind66.github.io/AuditNexus/screen.html))

Three switchable views — operations, audit work and internal-control profile — with key metrics aggregated on one canvas.

**Working paper analysis**

![Working paper](assets/screenshots/02-working-paper.png)

**Audit Agent**

![Audit Agent](assets/screenshots/03-audit-agent.png)

**Knowledge base**

![Knowledge base](assets/screenshots/04-knowledge-base.png)

**AI interview**

![AI interview](assets/screenshots/05-ai-interview.png)

**Report generation**

![Report generation](assets/screenshots/06-report.png)

**Budget analysis**

![Budget analysis](assets/screenshots/07-budget.png)

---

## Contact

For more details and version information, please visit the GitHub repository.

To get in touch, open a [GitHub Issue](https://github.com/turbomind66/AuditNexus/issues) or email [gcjdsg@hotmail.com](mailto:gcjdsg@hotmail.com).

---

<sub>© 2026 AuditNexus. All rights reserved.</sub>
