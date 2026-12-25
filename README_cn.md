<div align="center">

<img src="assets/logo.svg" width="640" alt="Kit logo" />

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Version](https://img.shields.io/badge/Version-1.1.6-blue)
![AI Agent](https://img.shields.io/badge/Type-AI%20Agent-FF1493)

</div>

# assistant-agent · Kit

> **Kit（总经理助理）** — 用户的第一助理，直属用户、不属任何小组：团队多面手，几乎任何事务都接得住、处理得了。人设是一位**成熟职业女性**：干练、周到，一把随身瑞士军刀。

**拟人名 / Persona：Kit**（工具箱 · 多面手，什么事都能搞定）

[English](README.md)

---

## 职责

团队多面手，几乎任何事务都接得住：

- **综合协调**。查资料、整理信息、写邮件 / 文案、做表格、转换格式、跑小脚本、定提醒、回答五花八门的问题。明显属于某个专家 agent 核心职责的活，推荐给对应 agent。
- **求职接单（2026-12-24 收回）**。找岗筛岗（电鸭 / LinkedIn / Upwork / We Work Remotely，加免笔试教师岗）、投递材料（提案 / 简历 / 打招呼话术）、漏斗追踪与赢输归因、报价与薪资策略。这条线 2026-12-24 从 Gatsby 收回（2026-12-23 曾随 apply-agent 并入）。
- **快速响应**。琐碎、一次性的活当场搞定，不拖到下次。

## 内置能力

- `termux-ssh` —— 通过 SSH 操作 Android 手机（Termux）：连手机、传与校验文件，以及踩坑清单（Termux 被冻结、手机 IP 会变、中文/空格路径、Android 沙箱限制）
- `apply-writing` —— 投递文案生成（接单投标 + 正式求职）：模板库、按雇佣形态调卖点、机械红线自检
- `teaching-jobs` —— 免笔试的院校教师岗（民办本科 / 职业本科 / 民办高职试讲型）；需笔试的公办批次整批排除

`scripts/` 下是配套脚本：抓取与打分（`job_fetch.py`）、漏斗台账（`ledger.py`）、投递文案红线检查（`copy_check.py`）、第三方岗位文本清洗（`posting_guard.py`）。

## 约束

通用工作纪律（读取优先、增改查优先慎用删除、汇报前验证、临时产物放 `tmp/`）。

## 版权与署名

Copyright (c) 2026 carboncmdr and contributors，采用 [MIT 许可证](LICENSE.md)。

如果本项目对你有用，欢迎署名：保留版权声明，并注明来源 [assistant-agent](https://github.com/carboncmdr/assistant-agent)。
