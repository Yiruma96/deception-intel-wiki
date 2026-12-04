---
title: "[事件] 欧美陌生快递空包附二维码刷单与钓鱼合流（Brushing + Quishing）"
category: "密码框诱导"
hop: "Hop 26A"
active_period: "2025-02 – 2025-07"
region: "美国全境"
target_os: "实体邮政包裹 / 移动端摄像头扫码 / 移动浏览器"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 26A"
---

# [事件] 欧美陌生快递空包附二维码刷单与钓鱼合流（Brushing + Quishing）

> **归属类别**：`[密码框诱导] Credential & Password Lure` ｜ **活跃周期**：2025-02 – 2025-07 ｜ **主要波及地区**：美国全境 ｜ **目标端侧**：实体邮政包裹 / 移动端摄像头扫码 / 移动浏览器 ｜ **关联组织/家族**：跨国电商刷单与 Quishing 钓鱼合流团伙

## 一、事件核心摘要

美国邮政检查局（USPIS）与 FBI 于 2025 年接连发布国家级预警：传统“刷单空包（Brushing Scam）”已与二维码钓鱼（Quishing）合流，利用无寄件人小礼品包裹内附纸质二维码卡片诱导手机扫码，绕过邮件安全网关直接窃取信用卡、SSN 或诱导安装恶意 App。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 寄送无寄件人小额包裹：利用泄露地址寄出未订购的小礼品，刻意隐藏寄件人信息激发好奇心。
- 2. 卡片诱饵引导手机扫码：内附卡片以“查看寄件人身份”或“登记领取赠品/退换货”诱导扫码。
- 3. 绕过网关直达移动钓鱼页：手机扫码跳转至高仿电商/银行/政务钓鱼页，诱导输入信用卡、SSN 或授予应用权限。
- 4. 资金盗刷与虚假刷评：窃取支付数据盗刷，同时盗用受害人身份在电商平台刷虚假好评。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 预警机构：USPIS（2025-02）与 FBI（2025-07）；参考 FBI IC3 2025 Phishing/Spoofing 总损 $215,843,126。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG/page-tagger: 对摄像头扫码跳转的新注册域名要求输入信用卡/SSN 或下载 APK 实施高风险拦截。

## 五、一手权威信源

- [FBI Cyber Alert: Unsolicited Packages Containing QR Codes Used to Initiate Fraud Schemes (2025-07-31)](https://www.fbi.gov/investigate/cyber/alerts/2025/unsolicited-packages-containing-qr-codes-used-to-initiate-fraud-schemes)
- [USPIS Scam Article: Quishing (2025-02-20)](https://www.uspis.gov/news/scam-article/quishing)
