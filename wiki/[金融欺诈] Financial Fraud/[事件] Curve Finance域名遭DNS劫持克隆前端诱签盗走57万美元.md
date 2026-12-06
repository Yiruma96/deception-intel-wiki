---
title: "[事件] Curve Finance域名遭DNS劫持克隆前端诱签盗走57万美元"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-61B"
region: "全球"
date: "2022-08"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-61B"
  - "端侧界面诱骗"
---

# [事件] Curve Finance域名遭DNS劫持克隆前端诱签盗走57万美元

## 0. §四.4 界面诱骗一句话自检

> 受害者访问遭DNS劫持的curve.fi高仿克隆前端界面时，在正常域名背书下被弹出的异常合约授权确认窗诱导签名，短时间内损失约57.5万美元资产。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61B` ｜ **活跃地区**：全球 ｜ **时间**：`2022-08`
- **核心摘要**：Curve Finance官网域名遭DNS劫持并指向攻击者克隆前端，浏览器地址栏仍显示真实域名。访客在逼真交易界面被诱导签署恶意合约授权弹窗，短时间内损失约340枚ETH（折合57.5万美元）。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者劫持curve.fi域名DNS解析指向恶意服务器 → 2. 用户输入正确官网域名进入像素级克隆前端 → 3. 克隆页面弹出异常恶意合约授权请求 → 4. 用户点击确认签名后钱包资产被即时转走

## 3. 一手通报与诱骗话术原话

> If you have approved any contracts on Curve in the past few hours, please revoke immediately.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧代理应校验交互合约地址与协议官方白名单的一致性，对真实域名下突然变更的未知授权目标立即拦截预警。

## 5. 一手核验信源

1. [The Curve Finance DNS Hijack Explained - Guardian Security](https://guardian.security/blog/curve-dns-hijack-explained/)
