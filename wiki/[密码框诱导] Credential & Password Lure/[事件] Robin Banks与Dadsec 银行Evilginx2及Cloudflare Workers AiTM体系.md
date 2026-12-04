---
title: "[事件] Robin Banks与Dadsec 银行Evilginx2及Cloudflare Workers AiTM体系"
category: "密码框诱导"
hop: "Hop 24B"
active_period: "2022–2026（分支 Tycoon 2FA 于 2026-03 遭打击）"
region: "北美、欧洲及全球金融与企业用户"
target_os: "Web / 银行 / 加密交易所 / M365"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 24B"
---

# [事件] Robin Banks与Dadsec 银行Evilginx2及Cloudflare Workers AiTM体系

> **归属类别**：`[密码框诱导] Credential & Password Lure` ｜ **活跃周期**：2022–2026（分支 Tycoon 2FA 于 2026-03 遭打击） ｜ **主要波及地区**：北美、欧洲及全球金融与企业用户 ｜ **目标端侧**：Web / 银行 / 加密交易所 / M365 ｜ **关联组织/家族**：Robin Banks / Dadsec OTT（衍生 Rockstar/Tycoon 2FA）

## 一、事件核心摘要

Lookout 与 Cloudflare 披露两支代表性工业化 AiTM 体系：Robin Banks 集成 Evilginx2 与人工实时会话控制台专攻美欧银行与 Coinbase；Dadsec 则演化出 Rockstar 2FA 与深度滥用 Cloudflare Workers 的 Tycoon 2FA（2026 年 3 月遭 Cloudflare 与微软联合打击）。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 短信/邮件精准导流：仿冒 Bank of America、Chase、HSBC、Coinbase 或 M365 发送短信或钓鱼邮件。
- 2. 云端反分析拦截：借助 hCaptcha/Turnstile 或 Cloudflare Workers 脚本过滤安全扫描器。
- 3. Evilginx2 与实时面板中继：通过反向代理或“Manage Session”控制台实时向受害者下发 2FA 验证页。
- 4. 短窗截码接管账户：在令牌有效期内截获 OTP 或会话 Cookie，直接接管网银或企业邮箱。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- Robin Banks 路径特征：`dfsajsk.php`、`klssza.php`、`klsnew.php`；Dadsec 分支：Tycoon 2FA（2026-03 遭联合打击）。

## 四、一手权威报告逐字原话

> One of the notable features of this phishing kit is its ability to capture two-factor authentication (2FA) through evilginx2 Actor-in-the-Middle (AitM) capabilities, as reported by IronNet in the initial blog.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG/page-tagger: 针对托管于 Cloudflare Workers 等无服务器边缘节点的仿冒银行/M365 交互页实施强校验。

## 六、一手权威信源

- [Robin Banks Phishing as a Service - Lookout](https://www.lookout.com/threat-intelligence/article/robin-banks-phishing)
- [Tycoon 2FA Takedown (Dadsec lineage) - Cloudflare Cloudforce One](https://www.cloudflare.com/threat-intelligence/research/report/tycoon-2fa-takedown/)
