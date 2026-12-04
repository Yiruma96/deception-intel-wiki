---
title: "[事件] Smishing Triad（Darcula PhaaS）滥用iMessage与RCS绕过防火墙全球钓鱼"
category: "密码框诱导"
hop: "Hop 31A"
active_period: "2024-03 – 2025-04"
region: "美国（USPS）、英国及全球 100+ 国家"
target_os: "iOS（iMessage）/ Android（RCS）"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 31A"
---

# [事件] Smishing Triad（Darcula PhaaS）滥用iMessage与RCS绕过防火墙全球钓鱼

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2024-03 – 2025-04 ｜ **主要波及地区**：美国（USPS）、英国及全球 100+ 国家 ｜ **目标端侧**：iOS（iMessage）/ Android（RCS） ｜ **关联组织/家族**：Smishing Triad / Darcula 华语 PhaaS 生态

## 一、事件核心摘要

Netcraft 深度披露容器化 PhaaS 平台 `darcula`（2025 年演进为集成 AI 的 `Darcula-Suite`）：摒弃传统 PHP 改用 React + Docker 动用超 20,000 个钓鱼域名，利用免费加密的 iMessage/RCS 通道群发假邮政与高速费催缴消息，绕过运营商 SMS 防火墙窃取银行卡并绑定 Apple/Google Pay 套现。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 容器化部署高频轮换域名：租用 Darcula 平台生成仿冒 100+ 国邮政/高速费的 React 移动端钓鱼页。
- 2. iMessage/RCS 绕过 SMS 防火墙：借助加密 OTT 通道与“蓝色气泡”原生信任群发滞留包裹/欠费通知。
- 3. 移动端表单实时窃取卡密：诱导输入银行卡号、有效期、CVV 与 3DS 短信验证码。
- 4. 异机绑定移动钱包即刻盗刷：后台实时将卡片绑定至攻击者 Apple Pay/Google Pay 跨境刷卡套现。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 域名规模：20,000+；技术栈：JavaScript / React / Docker / Harbor；2025 升级 `Darcula-Suite`。

## 四、一手权威报告逐字原话

> Using iMessage and RCS rather than SMS to send text messages has the side effect of bypassing SMS firewalls, which is being used to great effect to target USPS along with postal services and other established organizations in 100+ countries.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG/page-tagger: 强化对 iMessage/RCS 中未知邮箱/国外号码发送的邮政与高速费短链检测。

## 六、一手权威信源

- [Out of the shadows: 'darcula' iMessage and RCS smishing attacks target USPS and global postal services - Netcraft](https://www.netcraft.com/blog/darcula-smishing-attacks-target-usps-and-global-postal-services)
