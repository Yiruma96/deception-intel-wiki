---
title: "[事件] Rilide恶意扩展向交易所网页注入高仿2FA验证弹窗诱骗输码盗币"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-65B"
region: "全球 / 加密资产用户"
date: "2023-04"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-65B"
  - "端侧界面诱骗"
---

# [事件] Rilide恶意扩展向交易所网页注入高仿2FA验证弹窗诱骗输码盗币

## 0. §四.4 界面诱骗一句话自检

> 受害者在访问真实加密货币交易所和邮箱网页时，被Rilide恶意扩展动态注入的高仿设备授权2FA弹窗与篡改后的确认邮件诱导输入验证码，导致后台自动提币盗走资产。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-65B` ｜ **活跃地区**：全球 / 加密资产用户 ｜ **时间**：`2023-04`
- **核心摘要**：恶意浏览器扩展Rilide伪装为Google Drive插件诱导安装，在受害者访问真实加密交易所与网银时停用CSP并实时注入高仿2FA弹窗，同时篡改提现确认邮件，骗取验证码完成自动盗币。

## 2. 端侧用户诱导行为链（四步法）

1. 通过恶意搜索广告或钓鱼页诱导安装伪装Google Drive的Rilide扩展 → 2. 扩展监控标签页并在访问交易所时注入高仿设备授权弹窗 → 3. 后台发起提币并篡改网页邮箱中的提现确认提示为设备授权 → 4. 受害者输入真实2FA验证码后攻击者自动划转钱包资产

## 3. 一手通报与诱骗话术原话

> New device authorization required: please enter your 2FA verification code to continue.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

仅从可信来源安装必要浏览器扩展并定期审计扩展权限，在交易提现时务必通过独立移动端App而非同一浏览器核验确认邮件。

## 5. 一手核验信源

1. [Help Net Security (citing Trustwave SpiderLabs): Rilide browser extension steals MFA codes](https://www.helpnetsecurity.com/2023/04/07/extension-steals-mfa-codes/)
2. [Pulsedive: Rilide - An Information Stealing Browser Extension](https://blog.pulsedive.com/rilide-an-information-stealing-browser-extension/)
