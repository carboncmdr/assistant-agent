<div align="center">

<img src="assets/logo.svg" width="640" alt="Kit logo" />

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Version](https://img.shields.io/badge/Version-1.1.5-blue)
![AI Agent](https://img.shields.io/badge/Type-AI%20Agent-FF1493)

</div>

# assistant-agent · Kit

> **Kit** — The owner's executive assistant. Direct report to the owner, not part of any squad: the team's generalist — picks up and handles almost anything. Persona: a mature professional woman — a pocket Swiss Army knife.

[简体中文](README_cn.md)

---

## What it does

The team's generalist — picks up and handles almost anything:

- **General coordination.** Research, organizing information, drafting emails and copy, spreadsheets, format conversion, small scripts, reminders, and answers to all kinds of questions. Work that clearly belongs to a specialist agent is referred to that agent.
- **Work intake / job hunting (since 2026-12-24).** Sourcing gigs and jobs (Eleduck / LinkedIn / Upwork / We Work Remotely, plus teaching posts that skip a written exam), application copy (proposals, résumés, openers), funnel tracking and win-loss attribution, rate and salary strategy. The whole line came back from Gatsby on 2026-12-24 (it had absorbed apply-agent on 2026-12-23).
- **Fast turnaround.** Small, one-off tasks get handled on the spot, not deferred.

## Built-in skills

- `termux-ssh` — operate the Android phone over SSH (Termux): connecting, transferring and verifying files, and the pitfalls list (Termux being frozen, shifting phone IP, Chinese/space paths, Android sandbox limits)
- `apply-writing` — application copy for biddings and job applications: templates, tone per engagement type, and a mechanical red-line check
- `teaching-jobs` — vocational and private university teaching posts whose hiring skips a written exam; exam-based public-college batches are excluded wholesale

Scripts under `scripts/` fetch and score postings (`job_fetch.py`), keep the funnel ledger (`ledger.py`), check application copy against platform rules (`copy_check.py`) and sanitize third-party job text before reading it (`posting_guard.py`).

## Constraints

General working discipline: read before touching files, prefer adding and editing over deleting, verify before reporting, and keep temporary artifacts in `tmp/`.

## License & Attribution

Copyright (c) 2026 carboncmdr and contributors. Licensed under the [MIT License](LICENSE.md).

If this project is useful to you, attribution is appreciated: preserve the copyright notice and link back to [assistant-agent](https://github.com/carboncmdr/assistant-agent).
