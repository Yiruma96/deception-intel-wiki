---
title: "[事件] EvilnoVNC 浏览器中间人远程流式真实登录窗实时绕过 MFA 窃密"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-62B"
region: "Global"
date: "2024-05"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-62B"
  - "端侧界面诱骗"
---

# [事件] EvilnoVNC 浏览器中间人远程流式真实登录窗实时绕过 MFA 窃密

## 0. §四.4 界面诱骗一句话自检

> 受害者在钓鱼链接打开的全屏noVNC远程浏览器画布中，被实时流式渲染的真实Gmail/M365官方登录窗诱导输入账密并完成MFA确认，导致活跃会话Cookie被直接劫持。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62B` ｜ **活跃地区**：Global ｜ **时间**：`2024-05`
- **核心摘要**：EvilnoVNC 等 BitM 钓鱼框架在攻击者服务器启动真实 Chromium 渲染 Gmail 或 M365 官方登录页，通过 HTML5 noVNC 画布实时流式投射到受害者浏览器中，在受害者完成账密与 MFA 验证后直接劫持活跃会话 Cookie。

## 2. 端侧用户诱导行为链（四步法）

1. 钓鱼链接引导打开全屏 noVNC 远程画布页 → 2. 界面实时渲染官方真实登录窗口与地址栏 → 3. 受害者在流式窗口输入账密并完成 MFA 验证 → 4. 攻击者直接接管远端真实浏览器的登录态 Cookie

## 3. 一手通报与诱骗话术原话

> Uses a real web browser to render the login page on the attack server, and serves the content to the victim's browser via VNC.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

采用绑定原始域名的 FIDO2/WebAuthn 硬件密钥认证，并在端侧检测全屏 Canvas/WebSocket 远程桌面流叠加登录界面的异常特征。

## 5. 一手核验信源

1. [Meddler-in-the-Middle Phishing Attacks Explained - Unit 42](https://unit42.paloaltonetworks.com/meddler-phishing-attacks/)
2. [AiTM phishing: How adversary-in-the-middle kits bypass MFA - Push Security](https://pushsecurity.com/blog/phishing-2-0-how-phishing-toolkits-are-evolving-with-aitm)
