---
title: "[事件] FaceStealer修图健身应用强制内置假Facebook登录框窃密集群"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-58B"
region: "全球"
date: "2022-05"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-58B"
  - "端侧界面诱骗"
---

# [事件] FaceStealer修图健身应用强制内置假Facebook登录框窃密集群

## 0. §四.4 界面诱骗一句话自检

> 受害者在200余款Play商店修图、健身与VPN应用启动时，被强制弹出的内置WebView假Facebook登录框以“登录方可使用”话术诱导输入社交账号密码，被注入脚本实时窃取。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58B` ｜ **活跃地区**：全球 ｜ **时间**：`2022-05`
- **核心摘要**：趋势科技披露200余款伪装修图、健身与VPN的Play商店应用内嵌FaceStealer窃密木马。应用启动后强制弹出“需登录Facebook方可使用”的内置WebView界面，注入脚本实时窃取受害者社交账密与会话Cookie。

## 2. 端侧用户诱导行为链（四步法）

1. 伪装美颜修图与日常健身应用上架Google Play → 2. 启动后强制弹出内置Facebook登录窗口阻断正常使用 → 3. 诱导用户在嵌入式浏览器输入社交账号与密码 → 4. 注入脚本截获账密与Cookie并回传用于欺诈推广

## 3. 一手通报与诱骗话术原话

> The fake fitness app prompts users to log in to Facebook through an embeddable browser, and then a piece of JavaScript code is injected into the loaded webpage to steal the credentials entered by the user.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧智能体应检测第三方应用内嵌WebView加载社交平台密码框的行为，强制提示改用官方App授权或独立系统浏览器登录。

## 5. 一手核验信源

1. [Fake Mobile Apps Steal Facebook Credentials, Cryptocurrency-Related Keys - Trend Micro](https://www.trendmicro.com/zh_hk/research/22/e/fake-mobile-apps-steal-facebook-credentials--crypto-related-keys.html)
2. [Over 200 Apps on Play Store Caught Spying on Android Users Using Facestealer - The Hacker News](https://thehackernews.com/2022/05/over-200-apps-on-play-store-caught.html)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Web_PDF_202601_FacebookAccountRecovery_TyposquatURI_Phish_b046d04b|Web 2026-01 假冒 Facebook 账号恢复支持中心 PDF 钓鱼实样（/URI -> maneger-accouintr-solutieonst[.]site）]]（`b046d04b61f3`，`Web`，永久落盘验证）
