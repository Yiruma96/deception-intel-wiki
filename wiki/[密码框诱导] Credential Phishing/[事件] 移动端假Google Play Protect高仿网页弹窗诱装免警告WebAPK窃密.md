---
title: "[事件] 移动端假Google Play Protect高仿网页弹窗诱装免警告WebAPK窃密"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-47B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "捷克/匈牙利/格鲁吉亚"
date: "2024-08"
ui_self_check: "受害者在浏览器高仿 Play 商店或 PWA 弹窗，被 \"download an update below\" 话术诱导安装免警告 WebAPK 并输入网银密码。"
tags:
  - "Hop-47B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 移动端假Google Play Protect高仿网页弹窗诱装免警告WebAPK窃密

## 0. §四.4 界面诱骗一句话自检
> 受害者在浏览器高仿 Play 商店或 PWA 弹窗，被 "download an update below" 话术诱导安装免警告 WebAPK 并输入网银密码。

## 1. 事件摘要与核心载体
ESET 披露双团伙运营的跨端移动钓鱼（含 `play-protect[.]pro` 节点），在移动浏览器渲染高仿 Google Play 页面引导安装 Chrome 静默生成的 WebAPK，零“未知来源”警告即可伪装成正版银行 App 盗密。

## 2. 端侧交互行为链（4 阶段）
1. 短信或广告点击进入高仿 Play 商店页 → 2. 按 "download an update below" 提示点击安装 → 3. Chrome 免警告静默生成桌面 WebAPK → 4. 打开高仿全屏登录页窃取网银凭证。

## 3. 权威披露原话与界面诱骗信号
> download an update below

## 4. 3B Agent 端侧防御与检测要点
端侧浏览器应对非官方商店域名引导安装全屏 PWA/WebAPK 弹出明确域名归属警告。

## 5. 权威一手信源
- [ESET Research: Be Careful What You Pwish For - Phishing in PWA](https://www.eset.com/blog/en/research/be-careful-what-you-pwish-for-phishing-in-pwa-applications/)
