---
title: "[事件] 假冒 DocuSign 与 Adobe 合同预览页叠加 BitB 登录框窃取 M365 凭据"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-62B"
region: "US / Global"
date: "2026-09"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-62B"
  - "端侧界面诱骗"
---

# [事件] 假冒 DocuSign 与 Adobe 合同预览页叠加 BitB 登录框窃取 M365 凭据

## 0. §四.4 界面诱骗一句话自检

> 受害者在高仿DocuSign/Adobe电子合同预览界面点击查看时，被叠加弹出的高仿Microsoft 365浏览器内模拟登录框（BitB）诱导输入企业邮箱密码。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62B` ｜ **活跃地区**：US / Global ｜ **时间**：`2026-09`
- **核心摘要**：攻击者滥用合法云托管服务发送“待审阅并签署更新合同”的电子签章诱饵邮件，串联 DocuSign、Adobe Acrobat 与 CAPTCHA 拦截页，最终在文档预览界面弹出高仿 Microsoft 365 的浏览器内（BitB）登录窗窃取企业凭据。

## 2. 端侧用户诱导行为链（四步法）

1. 邮件伪装 DocuSign/Adobe 合同签署提醒诱导点击 → 2. 经人机验证门控进入高仿电子合同预览界面 → 3. 点击查看触发高仿 M365 的 BitB 模拟登录弹窗 → 4. 输入企业邮箱密码后凭据实时回传攻击者服务器

## 3. 一手通报与诱骗话术原话

> If the target clicked the malicious URL, they would then see a login screen that was designed to look like other legitimate login screens.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应识别非系统原生窗口的伪造地址栏（BitB DOM 模态框），并禁止密码管理器在非官方微软登录域名下自动填充企业凭据。

## 5. 一手核验信源

1. [Browser-in-the-browser phishing campaign chains DocuSign, Adobe and Microsoft trust - Barracuda Blog](https://blog.barracuda.com/2026/09/08/browser-in-the-browser-phishing-docusign-adobe-microsoft)
2. [Cybersecurity Stop of the Month: E-Signature Phishing - Proofpoint](https://www.proofpoint.com/us/blog/email-and-cloud-threats/esignature-phishing-threat)
