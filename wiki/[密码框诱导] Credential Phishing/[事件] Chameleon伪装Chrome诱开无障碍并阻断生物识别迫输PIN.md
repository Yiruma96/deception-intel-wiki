---
title: "[事件] Chameleon伪装Chrome诱开无障碍并阻断生物识别迫输PIN"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-63A"
region: "英国、意大利等欧洲地区"
date: "2023-12"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-63A"
  - "端侧界面诱骗"
---

# [事件] Chameleon伪装Chrome诱开无障碍并阻断生物识别迫输PIN

## 0. §四.4 界面诱骗一句话自检

> 受害者在伪装成Google Chrome的恶意应用内，先被定制HTML操作指引页面诱导手动解除Android 13受限设置并开启无障碍权限，随后因指纹/人脸认证被木马主动阻断而被迫在界面输入解锁PIN码，致使凭据被无障碍窃取。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63A` ｜ **活跃地区**：英国、意大利等欧洲地区 ｜ **时间**：`2023-12`
- **核心摘要**：ThreatFabric披露安卓银行木马Chameleon生物识别绕过变种，常伪装Google Chrome传播，针对Android 13+借HTML页面引导绕过受限设置开启无障碍，并干扰指纹/人脸认证迫使用户改输PIN窃密。

## 2. 端侧用户诱导行为链（四步法）

1. 借Zombinder伪装Google Chrome诱骗用户侧载安装 → 2. 检测Android 13受限设置后弹出HTML图文指引诱开无障碍 → 3. 下发指令中断系统指纹或人脸生物识别流程 → 4. 迫使用户回退输入设备PIN码并通过无障碍捕获接管

## 3. 一手通报与诱骗话术原话

> Upon receiving confirmation of Android 13 Restricted Settings being present on the infected device, the banking trojan initiates the loading of an HTML page.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应监测包含“受限设置/无障碍开启教程”的WebView引导页，并对第三方应用异常中断系统生物识别弹窗的行为进行阻断。

## 5. 一手核验信源

1. [ThreatFabric: Android Banking Trojan Chameleon can now bypass any Biometric Authentication](https://www.threatfabric.com/blogs/android-banking-trojan-chameleon-is-back-in-action)

### 实测在野样本逆向剖析（直接挂载）
- [Chameleon (`com.because.toe` / `15569757`) — DirtyMeets交友+高等数学计算器外壳与21个大厂Launcher入口伪装实测逆向](samples/[sample]%20Chameleon_com.because.toe_15569757.md)
