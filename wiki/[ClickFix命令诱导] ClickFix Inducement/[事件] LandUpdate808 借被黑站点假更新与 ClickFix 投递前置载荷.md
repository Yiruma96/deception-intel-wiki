---
title: "[事件] LandUpdate808 借被黑站点假更新与 ClickFix 投递前置载荷"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-59A"
region: "北美/欧洲"
date: "2024-12"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-59A"
  - "端侧界面诱骗"
---

# [事件] LandUpdate808 借被黑站点假更新与 ClickFix 投递前置载荷

## 0. §四.4 界面诱骗一句话自检

> 受害者在被黑企业与资讯站点弹出的假浏览器更新或ClickFix故障修复框中，被诱导运行伪装更新脚本或执行剪贴板命令，投放MintsLoader等勒索前置载荷。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59A` ｜ **活跃地区**：北美/欧洲 ｜ **时间**：`2024-12`
- **核心摘要**：LandUpdate808（KongTuke）通过被黑站点注入跳转脚本，向定向访客展示假浏览器更新或修复弹窗，诱导点击运行恶意脚本并投放 MintsLoader 等勒索前置载荷。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者向大量被黑企业与资讯站点植入单行恶意跳转脚本 → 2. 经流量筛选后向目标访客展示假浏览器更新或 ClickFix 故障修复框 → 3. 诱导用户手动执行脚本或运行伪装更新文件 → 4. 拉取 MintsLoader 等多阶段加载器为后续窃密器或勒索团伙提供初始接入权限

## 3. 一手通报与诱骗话术原话

> LandUpdate808, a JavaScript downloader distributed through malicious or compromised websites via fake browser updates.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

部署恶意域名与流量分发系统拦截策略，并针对终端脚本下载执行链与未知加载器行为建立自动化告警响应。

## 5. 一手核验信源

1. ['Fix It' social-engineering scheme impersonates several brands - Malwarebytes](https://www.malwarebytes.com/blog/threat-intel/2024/12/fix-it-social-engineering-scheme-impersonates-several-brands)
2. [Sayonara, SocGholish: Operation Endgame Disrupts Major Cybercrime Operation - Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/sayonara-socgholish-operation-endgame-disrupts-major-cybercrime-operation)
3. [MintsLoader Malware Analysis (TAG-124 / LandUpdate808) - Recorded Future](https://www.recordedfuture.com/jp/research/uncovering-mintsloader-with-recorded-future-malware-intelligence-hunting)
