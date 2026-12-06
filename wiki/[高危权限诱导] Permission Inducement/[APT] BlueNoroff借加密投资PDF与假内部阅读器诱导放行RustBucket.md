---
title: "[APT] BlueNoroff借加密投资PDF与假内部阅读器诱导放行RustBucket"
category: "[高危权限诱导] Permission Inducement"
prefix: "[APT]"
hop: "Hop-59B"
region: "亚太/欧美"
date: "2023-04"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-59B"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] BlueNoroff借加密投资PDF与假内部阅读器诱导放行RustBucket

## 0. §四.4 界面诱骗一句话自检

> 受害者在假冒投资机构发来的加密PDF与专用Internal PDF Viewer.app引导流程中，被“使用内部阅读器打开方案”话术诱导手动绕过Gatekeeper放行未签名应用，触发RustBucket远控。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59B` ｜ **活跃地区**：亚太/欧美 ｜ **时间**：`2023-04`
- **核心摘要**：朝鲜BlueNoroff团伙伪装风投机构向加密与金融从业者发送打不开的加密PDF，随即引导对方下载并手动放行未签名的假“Internal PDF Viewer.app”，在假阅读器打开诱饵PDF时触发RustBucket多阶段远控木马。

## 2. 端侧用户诱导行为链（四步法）

1. 冒充投资机构发送无法正常打开的加密诱饵PDF → 2. 诱导下载专用Internal PDF Viewer.app并手动绕过Gatekeeper → 3. 在假阅读器内打开诱饵文档触发解密逻辑 → 4. 后台拉取RustBucket二阶段后门并驻留控机

## 3. 一手通报与诱骗话术原话

> Please open the encrypted investment proposal using our Internal PDF Viewer app.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

严禁为查看外部发来的PDF文档而安装对方指定的专用阅读器应用，更不得手动放行未签名的第三方.app。

## 5. 一手核验信源

1. [BlueNoroff APT group targets macOS with 'RustBucket' Malware - Jamf](https://www.jamf.com/blog/bluenoroff-apt-targets-macos-rustbucket-malware/)
2. [The DPRK strikes using a new variant of RUSTBUCKET - Elastic Security Labs](https://www.elastic.co/security-labs/threat-command/DPRK-strikes-using-a-new-variant-of-rustbucket)
