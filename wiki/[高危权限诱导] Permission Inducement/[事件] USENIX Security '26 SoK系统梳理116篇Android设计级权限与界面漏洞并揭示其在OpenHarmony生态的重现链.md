---
title: "[事件] USENIX Security '26 SoK系统梳理116篇Android设计级权限与界面漏洞并揭示其在OpenHarmony生态的重现链"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-08"
hop: "Hop-128A"
ui_self_check: "USENIX Security '26系统化盘点2010–2024年四大顶会与Black Hat共116篇Android设计级漏洞研究（涵盖无障碍、覆盖层与权限委派），并实证同类架构级诱骗面在OpenHarmony中的跨系统重现。"
---

# [事件] USENIX Security '26 SoK系统梳理116篇Android设计级权限与界面漏洞并揭示其在OpenHarmony生态的重现链

## 0. §四.4 界面诱骗一句话自检
> USENIX Security '26系统化盘点2010–2024年四大顶会与Black Hat共116篇Android设计级漏洞研究（涵盖无障碍、覆盖层与权限委派），并实证同类架构级诱骗面在OpenHarmony中的跨系统重现。

## 1. 事件摘要与核心载体
USENIX Security '26发表的系统化综述论文《SoK: History Doesn't Repeat Itself, but Android Design-Level Vulnerabilities Rhyme in OpenHarmony》对2010至2024年间发表于IEEE S&P、USENIX Security、ACM CCS、ISOC NDSS四大顶会及2015至2024年Black Hat（USA/Europe/Asia）的116篇Android设计级漏洞（DLV）文献进行全量梳理，提取权限模型、无障碍服务滥用（如DVa）、窗口覆盖与跨组件交互中的共性架构弱点，并逐一验证其在OpenHarmony新生态中的迁移与重现规律，为多端权限诱导防御提供跨操作系统设计基线。

## 2. 端侧交互行为链（4 阶段）
1. 梳理2010–2024年116篇Android设计级权限与界面交互漏洞共性成因 → 2. 聚焦无障碍滥用、悬浮窗覆盖与权限委派等在交互层难以仅靠静态审查消除的架构弱点 → 3. 将已验证的Android设计级诱导路径映射至OpenHarmony权限管理与UI子系统 → 4. 在跨端迁移过程中识别同类界面诱骗与权限边界失守风险并建立统一端侧基线

## 3. 权威披露核心信号与界面诱骗机制
> USENIX Security '26对116篇顶会与Black Hat Android设计级漏洞文献的SoK研究表明，无障碍、覆盖层与权限委派等架构级诱骗弱点正跨生态在OpenHarmony中重现。

## 4. 3B Agent 端侧防御与检测要点
端侧SG与HSDR应将Android已验证的无障碍、覆盖层与跨组件权限委派检测规则抽象为跨OS通用行为模型，在鸿蒙与Android双端同步落地防回归基线。

## 5. 权威一手信源
- [SoK: History Doesn't Repeat Itself, but Android Design-Level Vulnerabilities Rhyme in OpenHarmony - USENIX Security '26](https://www.usenix.org/system/files/usenixsecurity26-chen-hongkai.pdf)
