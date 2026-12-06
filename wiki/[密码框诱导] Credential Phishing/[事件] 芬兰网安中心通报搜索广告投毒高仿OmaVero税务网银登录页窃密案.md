---
title: "[事件] 芬兰网安中心通报搜索广告投毒高仿OmaVero税务网银登录页窃密案"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-68A"
region: "芬兰"
date: "2026-06"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-68A"
  - "端侧界面诱骗"
---

# [事件] 芬兰网安中心通报搜索广告投毒高仿OmaVero税务网银登录页窃密案

## 0. §四.4 界面诱骗一句话自检

> 受害者在搜索引擎置顶广告跳转的高仿芬兰税务局OmaVero与Nordea及OP网银认证网页界面，被办理税务查询需强身份认证的话术诱导输入网银账号密码与新设备绑定确认码。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-68A` ｜ **活跃地区**：芬兰 ｜ **时间**：`2026-06`
- **核心摘要**：芬兰网安中心通报攻击者利用搜索赞助广告与钓鱼信导流至高仿OmaVero及Nordea、OP网银登录页，以办理税务强认证为名诱导输入网银凭据与新设备确认码接管账户。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者购买OmaVero关键词搜索引擎置顶赞助广告或群发退税钓鱼通知 → 2. 用户点击后进入像素级复刻芬兰税务局与Suomi.fi强认证入口的钓鱼网站 → 3. 选择Nordea或OP等本地银行后在高仿网银页面输入银行用户名与一次性密码 → 4. 攻击者后台触发新移动银行设备注册并诱导受害者输入短信确认码彻底接管网银

## 3. 一手通报与诱骗话术原话

> On several different search engines, using the search term “OmaVero” has yielded a sponsored top search result that takes the user to a phishing site impersonating the real OmaVero website.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧浏览器应重点检测搜索广告跳转的仿冒政务强认证网关，并在非银行官方域名页面要求输入新设备激活确认码时立即拦截。

## 5. 一手核验信源

1. [The National Cyber Security Centre Finland's weekly review – 10/2023 - Traficom](https://kyberturvallisuuskeskus.fi/en/news/national-cyber-security-centre-finlands-weekly-review-102023)
2. [Kyberturvallisuuskeskuksen viikkokatsaus - 24/2026 - Traficomin Kyberturvallisuuskeskus](https://www.kyberturvallisuuskeskus.fi/fi/uutiset/kyberturvallisuuskeskuksen-viikkokatsaus-242026)
