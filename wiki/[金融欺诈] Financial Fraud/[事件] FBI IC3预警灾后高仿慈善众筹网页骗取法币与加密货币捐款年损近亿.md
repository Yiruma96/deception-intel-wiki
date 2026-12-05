---
title: "[事件] FBI IC3预警灾后高仿慈善众筹网页骗取法币与加密货币捐款年损近亿"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-50A"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "美国/全球"
date: "2025-01"
ui_self_check: "受害者在仿冒救灾募捐或众筹网页，被“灾难紧急救援”话术诱导捐赠法币或加密货币。"
tags:
  - "Hop-50A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] FBI IC3预警灾后高仿慈善众筹网页骗取法币与加密货币捐款年损近亿

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒救灾募捐或众筹网页，被“灾难紧急救援”话术诱导捐赠法币或加密货币。

## 1. 事件摘要与核心载体
FBI IC3（PSA250116）披露 2024 年接获超 4,500 起虚假慈善与救灾募捐投诉、损失约 9,600 万美元，典型手法为灾后迅速上线高仿众筹网页与 `.com` 仿冒慈善站点诱导提交信用卡或加密货币捐款。

## 2. 端侧交互行为链（4 阶段）
1. 借重大自然灾害或突发事件投放社媒募捐帖 → 2. 导流至高仿慈善或众筹网页 → 3. 诱导填写信用卡或向指定加密地址捐款 → 4. 截留善款并盗用提交的身份信息。

## 3. 权威披露原话与界面诱骗信号
> pose as charitable entities providing humanitarian aid or developing fundraising efforts, including monetary and cryptocurrency donations.

## 4. 3B Agent 端侧防御与检测要点
端侧对灾后新注册的 `.com` 募捐网页叠加加密货币收款地址触发高危提示。

## 5. 权威一手信源
- [FBI IC3 PSA250116: Charitable Fraud Related to Disasters](https://www.ic3.gov/PSA/2025/PSA250116)
