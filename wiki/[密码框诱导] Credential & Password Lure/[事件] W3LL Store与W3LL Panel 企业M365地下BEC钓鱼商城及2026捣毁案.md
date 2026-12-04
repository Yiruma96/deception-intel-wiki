---
title: "[事件] W3LL Store与W3LL Panel 企业M365地下BEC钓鱼商城及2026捣毁案"
category: "密码框诱导"
hop: "Hop 24B"
active_period: "2018–2026（2026-04 联合捣毁）"
region: "全球制造、IT、金融、医疗与律所"
target_os: "Web / Microsoft 365"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 24B"
---

# [事件] W3LL Store与W3LL Panel 企业M365地下BEC钓鱼商城及2026捣毁案

> **归属类别**：`[密码框诱导] Credential & Password Lure` ｜ **活跃周期**：2018–2026（2026-04 联合捣毁） ｜ **主要波及地区**：全球制造、IT、金融、医疗与律所 ｜ **目标端侧**：Web / Microsoft 365 ｜ **关联组织/家族**：W3LL Store 地下生态（服务 500+ 攻击者）

## 一、事件核心摘要

Group-IB 于 2026 年 4 月披露配合全球执法部门捣毁长期服务逾 500 名攻击者的 BEC 钓鱼地下帝国 W3LL Store，其核心为支持绕过 MFA 的私有套件 W3LL Panel（OV6 Panel）及 16 款外围发信与投毒工具。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 自研发信机精准群发：通过 W3LL SMTP Sender 群发嵌入受害者邮箱参数的武器化附件或钓鱼链接。
- 2. 反机器人过滤加载认证页：端侧绕过安全扫描校验后渲染高仿 Outlook/OneDrive/SharePoint 认证界面。
- 3. OV6 Panel 实时中继 MFA：W3LL Panel 作为中间人实时验证凭据并交互式完成微软 MFA 挑战。
- 4. 劫持会话实施高额 BEC：接管企业高管与财务邮箱，篡改发票与电汇指令窃取巨额资金。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 核心组件：W3LL Panel（OV6 Panel）+ 16 款配套工具；地下域名：`w3ll.store`；2026 年 4 月宣告捣毁。

## 四、一手权威报告逐字原话

> The criminal empire was built around a phishing kit called W3LL Panel (aka OV6 panel) — designed to bypass multi-factor authentication (MFA), along with a suite of 16 other tools for compromising corporate Microsoft 365 accounts.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- page-tagger: 识别武器化 HTML 附件与伪造 M365 认证中继流；SG: 阻断非官方域代理微软登录令牌。

## 六、一手权威信源

- [W3LL Unmasked: Takedown of a Global BEC Phishing-as-a-Service Ecosystem - Group-IB](https://www.group-ib.com/blog/w3ll-phishing-ecosystem-takedown/)
