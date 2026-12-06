---
title: "[事件] 瑞典假冒银行与警方诱导扫描虚假二维码批准BankID身份授权接管"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-61A"
region: "瑞典"
date: "2026-08"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-61A"
  - "端侧界面诱骗"
---

# [事件] 瑞典假冒银行与警方诱导扫描虚假二维码批准BankID身份授权接管

## 0. §四.4 界面诱骗一句话自检

> 受害者在冒充银行或警方的紧迫通知与BankID认证弹窗中，被诱导扫描恶意二维码并输入安全码批准身份授权，导致网银与数字身份被瞬间接管。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61A` ｜ **活跃地区**：瑞典 ｜ **时间**：`2026-08`
- **核心摘要**：攻击者冒充瑞典银行、警方或物流机构，通过短信、邮件或话术推送伪造二维码（Quishing），诱导受害者使用手机BankID扫描并在认证弹窗中输入安全码批准登录，瞬间接管网银与身份权限。

## 2. 端侧用户诱导行为链（四步法）

1. 冒充银行、政府或快递推送含恶意二维码的紧迫通知 → 2. 诱导受害者扫码进入伪造网站或远程扫描攻击者登录二维码 → 3. 受害者在BankID应用弹窗中输入密码批准身份授权 → 4. 攻击者接管受害者网银并盗转资金或冒名申贷

## 3. 一手通报与诱骗话术原话

> När du skannar QR-koden skickas du vidare till en falsk webbplats som försöker få dig att lämna uppgifter eller använda ditt BankID.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿在他人主动联系或催促下扫描未知二维码并批准BankID授权，使用前务必核对弹窗显示的发起方名称。

## 5. 一手核验信源

1. [Phishing, vishing och smishing? - BankID](https://www.bankid.com/privat/taenk-pa-saekerheten/phishing-vishing-smishing)
2. [Ny våg av bedrägerier - Polisen](https://polisen.se/aktuellt/nyheter/mitt/2026/augusti/ny-vag-av-bedragerier/)
