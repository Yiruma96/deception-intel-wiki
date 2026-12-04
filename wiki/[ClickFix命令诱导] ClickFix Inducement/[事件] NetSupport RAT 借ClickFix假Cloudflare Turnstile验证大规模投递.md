---
title: "[事件] NetSupport RAT 借ClickFix假Cloudflare Turnstile验证大规模投递"
category: "ClickFix命令诱导"
hop: "Hop 28B"
active_period: "2025-05 – 2026-07"
region: "全球医疗、法律、电信、零售与矿业企业"
target_os: "Windows"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 28B"
---

# [事件] NetSupport RAT 借ClickFix假Cloudflare Turnstile验证大规模投递

> **归属类别**：`[ClickFix命令诱导] ClickFix Inducement` ｜ **活跃周期**：2025-05 – 2026-07 ｜ **主要波及地区**：全球医疗、法律、电信、零售与矿业企业 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：SyncTDS / TrafficTDS 关联团伙

## 一、事件核心摘要

Unit 42（2025-07）与微软追踪显示，攻击者在被黑站点与仿冒 DocuSign/Okta 页嵌入带 `Verify you are human` 的假 Cloudflare Turnstile，通过隐藏 iframe `postMessage("trigger")` 静默写入带假验证码注释的混淆 PowerShell，最终借 `jp2launcher.exe` 侧加载落地 `client32.exe`（NetSupport RAT）。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 仿冒 SaaS/被黑站嵌入假 Turnstile：在假 DocuSign/Okta 页展示高度逼真的 Cloudflare 验证框。
- 2. 勾选触发 `postMessage` 写剪贴板：点击复选框播放假加载动画，隐藏 iframe 将混淆 PowerShell 写入剪贴板。
- 3. 假验证注释掩护运行框：引导 `Win+R` 粘贴，末尾附 `I am not a robot – reCAPTCHA Verification ID` 遮蔽真实命令。
- 4. 侧加载落地 NetSupport RAT：拉取 ZIP/MSI 或经 `jp2launcher.exe` 侧加载 `msvcp140.dll`，落地 `client32.exe` 并设登录自启。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 仿冒域：`docusign.sa.com`、`oktacheck.it.com`；落盘路径：`C:\ProgramData\SecurityCheck_v1\client32.exe`。

## 四、一手权威报告逐字原话

> When a user ticks the Verify you are human check box, this script animates a fake spinner through runVerification()and sends postMessage(“trigger”) to the parent window (the main landing page).

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- page-tagger: 检测 Cloudflare Turnstile 复选框触发 `navigator.clipboard.writeText` 与 `Win+R` 提示。

## 六、一手权威信源

- [Fix the Click: Preventing the ClickFix Attack Vector - Unit 42](https://unit42.paloaltonetworks.com/preventing-clickfix-attack-vector/)
- [Think before you Click(Fix) - Microsoft](https://www.microsoft.com/en-us/security/blog/2025/08/21/think-before-you-clickfix-analyzing-the-clickfix-social-engineering-technique/)
