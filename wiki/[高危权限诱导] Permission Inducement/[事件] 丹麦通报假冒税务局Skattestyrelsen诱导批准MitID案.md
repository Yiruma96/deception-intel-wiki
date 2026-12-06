---
title: "[事件] 丹麦通报假冒税务局Skattestyrelsen诱导批准MitID案"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-68A"
region: "丹麦"
date: "2025-06"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-68A"
  - "端侧界面诱骗"
---

# [事件] 丹麦通报假冒税务局Skattestyrelsen诱导批准MitID案

## 0. §四.4 界面诱骗一句话自检

> 受害者在仿冒丹麦税务局Skattestyrelsen网页及手机MitID数字身份App滑动确认界面，被申领退税或更新账户的话术诱导输入用户ID并盲目滑动批准网银接管请求。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-68A` ｜ **活跃地区**：丹麦 ｜ **时间**：`2025-06`
- **核心摘要**：攻击者伪造丹麦税务局Skattestyrelsen退税或快递短信导流高仿网页套取MitID账号，同步触发网银请求并诱导受害者在MitID应用中滑动批准授权接管账户。

## 2. 端侧用户诱导行为链（四步法）

1. 假冒丹麦税务局Skattestyrelsen或物流机构群发退税待领及信息核验短信 → 2. 导流至高仿官方网页诱导受害者输入个人资料及国家数字身份MitID用户名 → 3. 攻击者利用截获的用户名同步在后台发起受害者网银登录或支付授权请求 → 4. 诱导受害者误以为正在核验退税而在手机MitID应用中滑动批准高危授权

## 3. 一手通报与诱骗话术原话

> If others gain access to your MitID, they can impersonate you.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧身份认证App应校验发起方会话上下文一致性，当浏览器停留在可疑外链网页却收到网银登录或转账类数字身份滑动授权时应予以锁定提示。

## 5. 一手核验信源

1. [Phishing and fraud with MitID - MitID](https://www.mitid.dk/en-gb/security/phishing/)
2. [Forsøg på svindel: Sådan spotter du falske mails og sms'er - Skattestyrelsen](https://skat.dk/sikkerhed/pas-paa-falske-mails-og-identitetstyveri/saadan-spotter-du-falske-mails-og-smser)
