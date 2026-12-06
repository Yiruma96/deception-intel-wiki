---
title: "[事件] SmartApeSG 被黑网站注入假浏览器更新与假验证投递窃密木马"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-59A"
region: "全球"
date: "2025-08"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-59A"
  - "端侧界面诱骗"
---

# [事件] SmartApeSG 被黑网站注入假浏览器更新与假验证投递窃密木马

## 0. §四.4 界面诱骗一句话自检

> 受害者在被黑合法网站弹出的假Chrome更新横幅或假CAPTCHA验证框中，被验证指引诱导粘贴执行高度混淆的ClickFix命令，落地NetSupport RAT与StealC窃密器。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59A` ｜ **活跃地区**：全球 ｜ **时间**：`2025-08`
- **核心摘要**：SmartApeSG（ZPHP）入侵合法网站注入恶意脚本，向访客弹出假 Chrome 更新横幅或假人机验证，诱导手动执行混淆命令，分阶段植入 NetSupport RAT 与 StealC 窃密器。

## 2. 端侧用户诱导行为链（四步法）

1. 合法网站被注入恶意脚本并按浏览器指纹过滤访客 → 2. 页面弹出仿冒 Chrome 更新横幅或假验证码弹窗 → 3. 诱导用户下载运行伪装更新包或通过 ClickFix 粘贴执行高度混淆命令 → 4. 侧载落地 NetSupport RAT 建立持久化控制并继续投放 StealC v2 窃取凭证

## 3. 一手通报与诱骗话术原话

> A multi-stage attack chain linked to SmartApeSG is exploiting compromised websites by injecting fake CAPTCHA pages that trick users into executing hidden commands through a ClickFix-style script.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

严禁通过第三方网页弹窗下载浏览器更新或执行验证命令，在终端对异常脚本解释器与非授权远控软件进程实施行为阻断。

## 5. 一手核验信源

1. [SmartApeSG uses fake CAPTCHAs to deploy NetSupport RAT and StealC v2 - Broadcom](https://www.broadcom.com/support/security-center/protection-bulletin/smartapesg-uses-fake-captchas-to-deploy-netsupport-rat-and-stealc-v2)
2. [Beware Fake Browser Updates: TA569, Rogueraticate & More - Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/are-you-sure-your-browser-date-current-landscape-fake-browser-updates)
3. [SmartApeSG Returns with Unique Obfuscation Techniques - Blumira](https://www.blumira.com/blog/smartapesg-returns-with-unique-obfuscation-techniques)
