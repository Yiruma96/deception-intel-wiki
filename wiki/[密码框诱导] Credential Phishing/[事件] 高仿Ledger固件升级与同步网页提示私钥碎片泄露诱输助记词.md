---
title: "[事件] 高仿Ledger固件升级与同步网页提示私钥碎片泄露诱输助记词"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-50B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球/硬件钱包"
date: "2025-08"
ui_self_check: "受害者在高仿钱包固件更新/同步页，被“私钥碎片泄露需重同步”话术诱导选择设备后输入 24 词助记词。"
tags:
  - "Hop-50B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 高仿Ledger固件升级与同步网页提示私钥碎片泄露诱输助记词

## 0. §四.4 界面诱骗一句话自检
> 受害者在高仿钱包固件更新/同步页，被“私钥碎片泄露需重同步”话术诱导选择设备后输入 24 词助记词。

## 1. 事件摘要与核心载体
卡巴斯基 2025 年 8 月披露针对 Ledger 用户的精细网页钓鱼：伪造安全漏洞邮件导流至高仿设备选择页面，声称存在同步异常或固件缺陷，选中设备型号后弹窗诱导输入 24 词助记词即瞬间夺权。

## 2. 端侧交互行为链（4 阶段）
1. 收到“Ledger 漏洞需紧急同步固件”钓鱼邮件 → 2. 打开高仿设备型号选择网页 → 3. 弹出恢复同步界面诱导输入 24 词助记词 → 4. 攻击者异地导入助记词转空全部硬件钱包资产。

## 3. 权威披露原话与界面诱骗信号
> The whole point of the site is to get you to enter your seed phrase after you select your device.

## 4. 3B Agent 端侧防御与检测要点
任何网页弹窗要求在键盘输入硬件钱包 24 词助记词 100% 为钓鱼，端侧浏览器插件直接拦截助记词输入框。

## 5. 权威一手信源
- [Kaspersky Blog: Phishing Scam Targeting Ledger Users](https://www.kaspersky.com/blog/ledger-vulnerability-phishing-scheme-2/54182/)
