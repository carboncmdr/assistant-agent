<div align="center">

<img src="assets/logo.svg" width="640" alt="Kit logo" />

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Version](https://img.shields.io/badge/Version-1.1.5-blue)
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
- **分工衔接**。工作接单 / 求职（找单找岗、投递、找工作）整体归 Gatsby（social-agent，中文名「社交智能体」）专门负责（2026-12-23 起；原 apply-agent / Hopkins 已并入）。
- **快速响应**。琐碎、一次性的活当场搞定，不拖到下次。

## 内置能力

- `language-partner` —— 找真人语言交换伙伴（语伴）：渠道选择、开场话术、安全注意
- `termux-ssh` —— 通过 SSH 操作 Android 手机（Termux）：连手机、传与校验文件，以及踩坑清单（Termux 被冻结、手机 IP 会变、中文/空格路径、Android 沙箱限制）

## 约束

通用工作纪律（读取优先、增改查优先慎用删除、汇报前验证、临时产物放 `tmp/`）。

## 版权与署名

Copyright (c) 2026 carboncmdr and contributors，采用 [MIT 许可证](LICENSE.md)。

如果本项目对你有用，欢迎署名：保留版权声明，并注明来源 [assistant-agent](https://github.com/carboncmdr/assistant-agent)。
