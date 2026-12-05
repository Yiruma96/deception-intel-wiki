---
title: "[事件] Google搜索广告投毒定向仿冒PuTTY与WinSCP攻击企业IT运维人员"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-45A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/IT运维"
date: "2025-07"
tactics: ["Initial Access", "Execution"]
tags:
  - "Hop-45A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Google搜索广告投毒定向仿冒PuTTY与WinSCP攻击企业IT运维人员

## 1. 事件摘要与核心载体
Zscaler 2025 年 7 月情报披露，恶意广告团伙持续瞄准企业 IT 管理员与运维工程师，通过 Google 搜索竞价广告仿冒 PuTTY、WinSCP、FileZilla 等高频运维工具官网，诱骗下载带毒安装包释放 CleanUpLoader 持久化，并经常直接导流至 Rhysida 等勒索软件入侵。

## 2. 端侧交互行为链（4 阶段）
1. 投放高仿 PuTTY、WinSCP 官方下载站点的搜索引擎置顶广告 → 2. 企业 IT 管理员搜索下载工具时误入钓鱼站并运行带毒安装程序 → 3. 后台释放 CleanUpLoader 建立持久化并收集域管理员凭证 → 4. 下发窃密载荷或向企业核心内网投放勒索软件。

## 3. 权威披露原话与诱骗信号
> The activity we observed in June 2025 was primarily due to users attempting to download PuTTY or WinSCP

## 4. 3B Agent 端侧防御与检测要点
企业 IT 运维常用工具须统一从内部受管软件源（Winget/Chocolatey 私有源或 MDM）安装，禁止管理员通过搜索引擎临时下载可执行文件。

## 5. 权威一手信源
- [Zscaler ThreatLabz: Intelligence Insights - Fake PuTTY & WinSCP Ads](https://www.zscaler.com/jp/blogs/product-insights/intelligence-insights-july-2025)
