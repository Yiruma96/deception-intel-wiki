---
title: "[事件] 滥用浏览器全屏接口隐藏真实地址栏伪造Figma登录窗窃取账户凭据"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-67B"
region: "全球"
date: "2025-05"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-67B"
  - "端侧界面诱骗"
---

# [事件] 滥用浏览器全屏接口隐藏真实地址栏伪造Figma登录窗窃取账户凭据

## 0. §四.4 界面诱骗一句话自检

> 受害者在高仿SaaS登录网页界面，被常规登录按钮交互诱导点击并触发浏览器全屏模式遮蔽真实地址栏，进而在伪造全屏认证窗口中输入账户凭据。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-67B` ｜ **活跃地区**：全球 ｜ **时间**：`2025-05`
- **核心摘要**：攻击者通过恶意广告将用户引流至高仿Figma页面，诱导点击登录按钮触发浏览器全屏模式遮蔽父窗口可疑地址栏，展示伪造认证界面诱骗受害者输入账号密码。

## 2. 端侧用户诱导行为链（四步法）

1. 投放搜索广告引流至高仿应用首页 → 2. 诱导点击登录按钮触发浏览器全屏接口 → 3. 全屏伪造窗口完全遮挡原始地址栏 → 4. 受害者在伪造认证页输入账号凭据

## 3. 一手通报与诱骗话术原话

> Unlike traditional BitM pop-ups, the fullscreen BitM window completely covers the parent window, leaving no suspicious URLs on screen when the victim enters their credentials.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

部署支持全屏视觉欺骗检测的端侧防护或推行绑定源站域名的硬件通行密钥以阻断凭据中继。

## 5. 一手核验信源

1. [Safari Vulnerability Enables Attackers to Steal Credentials with Fullscreen BitM Attacks - SquareX Labs](https://labs.sqrx.com/fullscreen-bitm-f2634a91e6a5)
2. [Abusing Modern Browser Features for Phishing - Certitude Consulting](https://certitude.consulting/blog/en/abusing-modern-browser-features-for-phishing/)
