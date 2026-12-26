<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/3d/banner-dark.svg"><img src="assets/3d/banner-light.svg" alt="Murat Can Nergiz, computer engineering student in Warsaw. AI that is checked before it acts." width="100%"></picture>

<a href="https://www.linkedin.com/in/murat-can-nergiz-612471317/"><img src="https://img.shields.io/badge/LinkedIn-Murat_Can_Nergiz-0A66C2?style=for-the-badge" alt="LinkedIn"/></a>
<a href="mailto:muratcannergiz0@gmail.com"><img src="https://img.shields.io/badge/Email-muratcannergiz0%40gmail.com-1f62b0?style=for-the-badge" alt="Email"/></a>

</div>

One idea runs through my projects: **a model may suggest, but something checkable decides.** That can be a
gate in the code, a measurement, or a person who has to approve.

I study computer engineering and am looking for a **junior AI engineer** role.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/3d/numbers-dark.svg"><img src="assets/3d/numbers-light.svg" alt="Reply Guard: F1 from 0.06 to 0.72 after training, on unseen sentence patterns. AI Evaluation: 152 test cases for two systems run in CI. OpsPulse: 21 of 21 quotes exist in the code, on held-out cases. ATA RAG: answers in 4 languages link their sources." width="100%"></picture>

<div align="center"><sub>Where each number comes from, and what it does not prove, is in the README of the project.</sub></div>

## Selected work

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/codcreater1/reply-guard"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/3d/card-reply-guard-dark.svg"><img src="assets/3d/card-reply-guard-light.svg" alt="" width="100%"></picture></a>
<h3><a href="https://github.com/codcreater1/reply-guard">Reply Guard</a></h3>

A small model that catches support-bot replies contradicting the order record. Trained on a laptop, with the <b>LoRA layer and training loop written from scratch</b>. Two large hosted models still beat it, and the README shows where and why.

<sub>LoRA · MLX · Qwen2.5-1.5B · bootstrap intervals</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/codcreater1/OpsPulse-AI-Autonomous-Incident-Response-RCA-Agent"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/3d/card-opspulse-dark.svg"><img src="assets/3d/card-opspulse-light.svg" alt="" width="100%"></picture></a>
<h3><a href="https://github.com/codcreater1/OpsPulse-AI-Autonomous-Incident-Response-RCA-Agent">OpsPulse AI</a></h3>

Finds the root cause of a crash and proposes a patch. Every quote must appear <b>word for word in the code</b>, or the model has to try again. A third of the accepted patches still failed the real test, so a person decides.

<sub>LLM agent · quality gate · human approval</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/codcreater1/ata-rag"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/3d/card-ata-rag-dark.svg"><img src="assets/3d/card-ata-rag-light.svg" alt="" width="100%"></picture></a>
<h3><a href="https://github.com/codcreater1/ata-rag">ATA RAG</a></h3>

Answers questions about a university and links its sources. Vector search and BM25 are combined, so both meaning and exact terms count. When the match is weak, it <b>says that it found nothing</b> instead of guessing.

<sub>FastAPI · pgvector · BM25 · Gemini · Langfuse</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/codcreater1/AI-Evaluation"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/3d/card-ai-evaluation-dark.svg"><img src="assets/3d/card-ai-evaluation-light.svg" alt="" width="100%"></picture></a>
<h3><a href="https://github.com/codcreater1/AI-Evaluation">AI Evaluation Platform</a></h3>

Asks two AI systems the same questions again and again, and turns a pull request red when they get worse. Every miss is traced, because <b>some were the model's fault and some the test's own</b>.

<sub>Python · GitHub Actions · Langfuse</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/codcreater1/gated-video-pipeline"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/3d/card-gated-video-dark.svg"><img src="assets/3d/card-gated-video-light.svg" alt="" width="100%"></picture></a>
<h3><a href="https://github.com/codcreater1/gated-video-pipeline">Gated Video Pipeline</a></h3>

Turns an idea into a finished children's video. Gates stop a film that comes too soon, costs too much or looks too much like the last 50, and <b>only a person can publish it</b>.

<sub>Python · FastAPI · n8n · Remotion</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/codcreater1/agentic-internship-coordinator"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/3d/card-coordinator-dark.svg"><img src="assets/3d/card-coordinator-light.svg" alt="" width="100%"></picture></a>
<h3><a href="https://github.com/codcreater1/agentic-internship-coordinator">Agentic Internship Coordinator</a></h3>

Sorts internship applications into four outcomes. The model gives a score, <b>ordinary code decides</b>. When the model is down, the case waits for a person instead of being rejected.

<sub>LangGraph · FastAPI · React · n8n</sub>
</td>
</tr>
</table>

**More projects**

- [Internship Report Reviewer](https://github.com/codcreater1/Internship-report-reviewer): countable checks decide, the model only reads and asks questions
- [Task Execution Agent](https://github.com/codcreater1/agent-assignment): plans steps, asks when something is unclear, calls tools
- [Vision Tracker](https://github.com/codcreater1/vision-tracker): face and hand tracking from a webcam in real time
- [AI Code Analyzer](https://github.com/codcreater1/ai-code-analyzer): static checks for quality and security problems in six languages

## What I work with

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/3d/stack-dark.svg"><img src="assets/3d/stack-light.svg" alt="Models: LoRA fine-tuning, MLX, RAG, LangGraph agents. Evaluation: Langfuse, own metrics, bootstrap intervals, pytest. Backend: Python, FastAPI, PostgreSQL with pgvector. Delivery: Docker, GitHub Actions, n8n." width="100%"></picture>

Also: React, JavaScript and C++.

## Activity

<div align="center">

<img src="https://raw.githubusercontent.com/codcreater1/codcreater1/main/profile-3d-contrib/profile-night-rainbow.svg" width="100%" alt="3D contribution graph"/>

<h3>⚡ Recent Activity</h3>

<!--ACTIVITY:START-->
| Repo | Commit | Date |
|---|---|---|
| [`AI-Evaluation`](https://github.com/codcreater1/AI-Evaluation) | PR merged: README: results of December next to September | 2026-12-25 |
| [`AI-Evaluation`](https://github.com/codcreater1/AI-Evaluation) | PR merged: Fix the evaluation gate: expired test dates and the missing  | 2026-12-25 |
| [`AI-Evaluation`](https://github.com/codcreater1/AI-Evaluation) | PR merged: README: one cube per test case, and what the misses mean | 2026-12-25 |
| [`OpsPulse-AI-Autonomous-Incident-Response-RCA-Agent`](https://github.com/codcreater1/OpsPulse-AI-Autonomous-Incident-Response-RCA-Agent) | PR merged: README: 3D overview and measured results up front | 2026-12-25 |
| [`agentic-internship-coordinator`](https://github.com/codcreater1/agentic-internship-coordinator) | PR merged: README: 3D overview and who decides what | 2026-12-25 |
<!--ACTIVITY:END-->

<img src="https://codcreater1.github.io/Murat-Can-Nergiz/github-snake-dark.svg" alt="Contribution snake"/>
</div>

<!-- last-active: 2026-07-31 -->
