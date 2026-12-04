---
title: "[事件] TeaBot（Anatsa）假PDF阅读器轮换上架Play覆盖600家银行木马"
category: "高危权限诱导"
hop: "Hop 28A"
active_period: "2020–2025"
region: "美、英、德/奥/瑞（DACH）、韩、新等全球"
target_os: "Android"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 28A"
---

# [事件] TeaBot（Anatsa）假PDF阅读器轮换上架Play覆盖600家银行木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2020–2025 ｜ **主要波及地区**：美、英、德/奥/瑞（DACH）、韩、新等全球 ｜ **目标端侧**：Android ｜ **关联组织/家族**：Anatsa / TeaBot 运营团伙

## 一、事件核心摘要

ThreatFabric 持续监测的顶级银行木马 Anatsa（TeaBot）瞄准全球近 600 款金融应用，通过多开发者账号轮换上架伪装 `PDF Reader` / 文档编辑器的纯净壳（单波次 5 款超 30,000 次安装），借 GitHub 托管二阶段“插件”规避商店审核并实施本机设备接管（DTO）。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 广告导流与延迟投毒：广告引流至 Google Play 下载纯净 PDF 阅读器壳，过审后通过版本更新注入下载器。
- 2. GitHub 拉取伪装插件：借文档工具合理持有 `REQUEST_INSTALL_PACKAGES` 权限，从 GitHub 拉取并诱导安装 Anatsa“插件”。
- 3. 600 应用覆盖与击键窃密：针对近 600 款银行 App 投放覆盖层并记录键盘，窃取账密与余额。
- 4. 本机 DTO 无感盗刷：直接在受害者日常设备上发起欺诈转账以逃避银行设备指纹风控。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- Dropper 包名：`lsstudio.pdfreader.powerfultool.allinonepdf.goodpdftools`（SHA-256 `ecce34c0ba83120ccf1f8e1640cd867fbfeb490dbc8a41d1cf8c577d508819c3`）等 5 款。

## 四、一手权威报告逐字原话

> The focus of the ongoing campaign is banks from US, UK, and DACH, while the target list of the malware contains almost 600 financial applications from all over the world.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 严格审计文档/PDF 类应用请求 `REQUEST_INSTALL_PACKAGES` 从 GitHub 等外部源安装“插件 APK”。

## 六、一手权威信源

- [Anatsa banking Trojan hits UK, US and DACH with new campaign - ThreatFabric](https://www.threatfabric.com/blogs/anatsa-hits-uk-and-dach-with-new-campaign)
