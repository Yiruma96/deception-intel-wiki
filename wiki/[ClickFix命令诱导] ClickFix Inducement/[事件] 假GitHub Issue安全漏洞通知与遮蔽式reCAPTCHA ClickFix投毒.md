---
title: "[事件] 假GitHub Issue安全漏洞通知与遮蔽式reCAPTCHA ClickFix投毒"
category: "ClickFix命令诱导"
hop: "Hop 28B"
active_period: "2024-09 – 2025"
region: "全球 300+ 组织与数千个公开代码仓库开发者"
target_os: "Windows"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 28B"
---

# [事件] 假GitHub Issue安全漏洞通知与遮蔽式reCAPTCHA ClickFix投毒

> **归属类别**：`[ClickFix命令诱导] ClickFix Inducement` ｜ **活跃周期**：2024-09 – 2025 ｜ **主要波及地区**：全球 300+ 组织与数千个公开代码仓库开发者 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：Lumma Stealer 开发者定向钓鱼团伙

## 一、事件核心摘要

Proofpoint（2024-11）披露攻击者在数千个公开 GitHub 仓库批量创建假“Security Vulnerability” Issue/评论，借 `github.com` 合法邮件通知绕过网关，引流至基于 `reCAPTCHA Phish` 改造的仿冒页，并在剪贴板 PowerShell 末尾拼接假验证文本以遮蔽 `Win+R` 窄框内的恶意代码投递 Lumma。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 批量发 Issue 借官方邮件触达：在公开仓库发表假漏洞警告评论，触发 `github.com` 官方邮件发往维护者。
- 2. 点击跳转仿冒 GitHub 验证页：开发者点击邮件内修复链接落入高仿 GitHub 安全扫描站点（`github-scanner.com`）。
- 3. 窄输入框文本遮蔽写剪贴板：假 reCAPTCHA 写入末尾带长段正常提示文本的 PowerShell，遮盖前端恶意命令。
- 4. 粘贴执行落地 Lumma Stealer：开发者按步骤运行后窃取浏览器凭据、代码令牌与加密资产。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 载荷域：`github-scanner.com/l6E.exe`；开源改造工具：`reCAPTCHA Phish`；波及 300+ 组织。

## 四、一手权威报告逐字原话

> The landing page contained a fake reCAPTCHA message at the end of the copied command so the target would not see the actual malicious command in the run-box when the malicious command was pasted.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 检测 `Win+R` 粘贴文本中含大量空格/注释后缀遮蔽前端 PowerShell/curl 下载指令。

## 六、一手权威信源

- [Security Brief: ClickFix Social Engineering Technique Floods Threat Landscape - Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/security-brief-clickfix-social-engineering-technique-floods-threat-landscape)
