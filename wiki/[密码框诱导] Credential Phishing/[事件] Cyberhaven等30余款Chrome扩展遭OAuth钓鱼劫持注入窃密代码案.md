---
title: "[事件] Cyberhaven等30余款Chrome扩展遭OAuth钓鱼劫持注入窃密代码案"
category: "密码框诱导"
hop: "Hop 30B"
active_period: "2024-12"
region: "全球数十万 Chrome 终端用户"
target_os: "Chrome / Chromium 浏览器扩展"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 30B"
---

# [事件] Cyberhaven等30余款Chrome扩展遭OAuth钓鱼劫持注入窃密代码案

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2024-12 ｜ **主要波及地区**：全球数十万 Chrome 终端用户 ｜ **目标端侧**：Chrome / Chromium 浏览器扩展 ｜ **关联组织/家族**：Chrome 扩展 OAuth 供应链钓鱼团伙

## 一、事件核心摘要

Obsidian Security、eSentire 与 Sekoia 披露：2024 年 12 月 24 日攻击者向 Cyberhaven 等 30 余款 Chrome 扩展开发者发送钓鱼邮件，诱导授权恶意 Google OAuth 应用 `Privacy Policy Extension` 绕过 MFA 与高级保护，篡改发布含窃密代码的新版扩展（如 Cyberhaven `v24.10.4`）自动推送给海量终端。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 政策违规钓鱼邮件定向触达：向 Chrome 扩展开发者发送仿冒商店政策下架警告邮件。
- 2. 正规 Google OAuth 流绕过 MFA：诱导点击链接授权恶意 OAuth 应用 `Privacy Policy Extension` 夺取发布权。
- 3. 篡改上传过审自动推送：向 `worker.js`/`content.js` 植入窃密逻辑并通过商店审核静默更新至数十万浏览器。
- 4. 窃取会话与广告账号凭据：在终端浏览器拦截 Facebook Ads 等敏感会话 Cookie 回传 C2。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 恶意 OAuth 应用：`Privacy Policy Extension`；受波及扩展：Cyberhaven `v24.10.4`、`emedckhdnioeieppmeojgegjfkhdlaeo`、`lbneaaedflankmgmfbmaplggbmjjmbae`、`hihblcmlaaademjlakdpicchbjnnnkbo`。

## 四、一手权威报告逐字原话

> When the employee clicked the link, they were redirected to a legitimate Google authorization flow for a malicious OAuth application named “Privacy Policy Extension.” Despite multi-factor authentication (MFA) and Google Advanced Protection being enabled, the attacker successfully gained access.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR/SG: 监控已安装浏览器扩展静默更新后突然向未知新域名外发 Cookie 与 OAuth 令牌。

## 六、一手权威信源

- [Behind the Breach: Malicious Attack on Cyberhaven's Chrome Extension Developer Team - Obsidian Security](https://www.obsidiansecurity.com/resource/behind-the-breach-malicious-attack-on-cyberhavens-chrome-extension-developer-team)
- [Targeted supply chain attack against Chrome browser extensions - Sekoia](https://www.sekoia.com/blog/targeted-supply-chain-attack-against-chrome-browser-extensions)
