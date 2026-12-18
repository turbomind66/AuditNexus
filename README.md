<div align="center">

# AuditNexus

**AI 驱动的智慧审计分析平台**
AI-Powered Audit Intelligence Platform

> 让散落的台账、合同与系统数据，变成可复核的审计底稿、报告与结论。

[![Version](https://img.shields.io/badge/version-V6.3-blue.svg)](https://github.com/turbomind66/AuditNexus)

[官方网站](https://turbomind66.github.io/AuditNexus/) · [核心能力](#核心能力) · [界面预览](#界面预览) · [联系与反馈](#联系与反馈)

**中文** · [English](README-en.md)

</div>

---

审计人员日常面对的，是几十张台账、几万行流水和一套固定的报告体例。

AuditNexus 把这些重复劳动收进一条标准链路：

**上传资料 → 自动核查 → 人工确认 → 输出成果**，全过程留痕、可追溯、可复核。

平台服务多个审计项目的日常工作，是其可靠的数据分析助手。

---

## 核心能力

**01 / ANALYSIS** — 经营与财务分析

按单位汇总预算、绩效、薪酬、经营等数据，一键生成结构化分析表。

**02 / WORKING PAPER** — 专项审计底稿

按审计点逐项核查，统一模板生成可签字的 Word 底稿。

**03 / HANDOVER** — 资料交接核查

核查交接资料与往来款项，输出差异清单。

**04 / REPORT** — 审计报告生成

按单位批量生成审计报告，缺失数据源明确留痕。

**05 / REVIEW** — 问题 · 评价 · 建议

按报告体例生成审计发现、评价与建议，逐条可改、自动注入报告。

**06 / INTERVIEW** — AI 访谈

与被访人对话，自动整理访谈要点，支持文档解析与断点续访。

**07 / AGENT** — 智能审计 Agent

一句话描述审计意图，自动拆解任务链并调度分析能力。

**08 / KNOWLEDGE** — 知识库

制度、规范、模板与案例统一入库，为智能分析提供可追溯参考。

**09 / API** — 开放接口

鉴权、限流、异步任务与结果下载的模块化接口。

> 平台能力按实际业务定制，以上为通用抽象。

---

## 设计理念

- **计算隔离** — 重计算在独立子进程执行，单点故障不扩散。
- **数据可追溯** — 结果标注来源，缺失数据明确占位，不静默编造。
- **人工在环** — AI 负责整理与初稿，审计判断始终由人确认。
- **内网友好** — 前端零外部依赖，可在隔离网络环境部署。
- **支持批量** — 单位、任期、数据日期由任务清单驱动。

---

## 技术架构

```mermaid
flowchart LR
    U["浏览器 / 被访人 / 外部程序"] --> W["Web 服务"]
    U --> A["开放 API · 密钥鉴权"]
    U --> I["访谈入口 · 令牌链接"]
    W --> Q["任务调度 · 并发闸门"]
    A --> Q
    Q --> P["业务子进程 · 分析 / 报告 / 生成"]
    P --> S[("数据存储 · 账号 / 统计 / 草稿")]
    P --> F["产物 · Excel / Word / zip"]
```

Python 3.11 · Flask / gunicorn · pandas / openpyxl · python-docx · SQLite · 原生 HTML/CSS/JS · OpenAI 兼容模型接口 · Docker Compose

---

## 界面预览

点击图片可看大图，完整画廊见[官方网站](https://turbomind66.github.io/AuditNexus/)。

**首页**

![首页](assets/screenshots/01-home.png)

**数据大屏**（[交互演示](https://turbomind66.github.io/AuditNexus/screen.html)）

运行态势、审计工作、内控画像三屏可切换，关键指标一屏聚合。

**底稿整理分析**

![底稿整理分析](assets/screenshots/02-working-paper.png)

**智能审计 Agent**

![智能审计 Agent](assets/screenshots/03-audit-agent.png)

**知识库管理**

![知识库管理](assets/screenshots/04-knowledge-base.png)

**AI 访谈**

![AI 访谈](assets/screenshots/05-ai-interview.png)

**审计报告生成**

![审计报告生成](assets/screenshots/06-report.png)

**预算分析**

![预算分析](assets/screenshots/07-budget.png)

---

## 联系与反馈

更多详情与版本信息，请访问 GitHub 仓库。

如需联系，可通过 [GitHub Issues](https://github.com/turbomind66/AuditNexus/issues) 提交，或发送邮件至 [gcjdsg@hotmail.com](mailto:gcjdsg@hotmail.com)。

---

<sub>© 2026 AuditNexus. All rights reserved.</sub>
