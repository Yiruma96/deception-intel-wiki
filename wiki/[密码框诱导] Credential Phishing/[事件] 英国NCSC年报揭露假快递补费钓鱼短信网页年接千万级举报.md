---
title: "[事件] 英国NCSC年报揭露假快递补费钓鱼短信网页年接千万级举报"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-50A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "英国/欧洲"
date: "2026-09"
ui_self_check: "受害者在仿冒快递短信网页，被“补缴微额运费/关税”话术诱导填入银行卡密与个人住址信息。"
tags:
  - "Hop-50A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 英国NCSC年报揭露假快递补费钓鱼短信网页年接千万级举报

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒快递短信网页，被“补缴微额运费/关税”话术诱导填入银行卡密与个人住址信息。

## 1. 事件摘要与核心载体
英国 NCSC 2026 年报披露 2025 年 9 月至 2026 年 8 月 SERS 累计接获超 1,340 万条钓鱼举报并移除 46 万个恶意 URL，其中假冒 Post Office/Evri/DPD 补缴小额运费网页诱导填入完整卡密与 CVV 为主力。

## 2. 端侧交互行为链（4 阶段）
1. 接收伪造包裹滞留补费短信 → 2. 点击短链进入高仿承运商追踪页 → 3. 填入银行卡号、CVV 与住址缴纳小额费用 → 4. 卡片遭盗刷或被引导安装恶意追踪 App。

## 3. 权威披露原话与界面诱骗信号
> Over 13.4 million reports received in the 12 months from Sep 25 to Aug 26

## 4. 3B Agent 端侧防御与检测要点
端侧短信过滤模型结合仿冒承运商网页信用卡输入检测，对小额补费页面实施强阻断。

## 5. 权威一手信源
- [UK NCSC: Annual Review 2026 - Securing UK's Internet](https://www.ncsc.gov.uk/collection/annual-review-2026/building-strong-foundations/securing-uks-internet)
