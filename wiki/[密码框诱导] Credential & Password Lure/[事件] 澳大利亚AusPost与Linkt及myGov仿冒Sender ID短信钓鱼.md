---
title: "[事件] 澳大利亚AusPost与Linkt及myGov仿冒Sender ID短信钓鱼"
category: "密码框诱导"
hop: "Hop 22B"
active_period: "2024–2026"
region: "澳大利亚"
target_os: "iOS / Android / 移动浏览器"
schema_version: v2.1
status: verified
sources_count: 3
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 22B"
---

# [事件] 澳大利亚AusPost与Linkt及myGov仿冒Sender ID短信钓鱼

> **归属类别**：`[密码框诱导] Credential & Password Lure` ｜ **活跃周期**：2024–2026 ｜ **主要波及地区**：澳大利亚 ｜ **目标端侧**：iOS / Android / 移动浏览器 ｜ **关联组织/家族**：SMS 钓鱼套件与 Sender ID 仿冒团伙

## 一、事件核心摘要

澳大利亚国家反诈中心（NASC）2025 年度报告录得全澳诈骗损失达 A$21.8 亿；攻击者滥用字母数字 Sender ID 将假 AusPost 快递、Linkt 过路费与 myGov 退税短信混入官方真实对话线程（2024 年仅 myGov 仿冒举报即超 23,700 起、损失 A$400 万）。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 仿冒官方 Sender ID 群发：利用短信通道漏洞伪造 `AusPost`、`Linkt`、`myGov` 发件人名称，直接合并入历史官方短信会话。
- 2. 制造逾期/退税紧迫感：谎称包裹地址不全、高速费欠缴将罚款或有待领取政府退税。
- 3. 高仿移动表单窃密：点击短链跳转至像素级仿冒的登录或缴费页，采集银行卡号、CVV、OTP 或 myGov 凭据。
- 4. 绑定移动钱包盗刷：实时截获短信验证码将受害者银行卡绑定至攻击者 Apple Pay/Google Pay 实施跨境盗刷。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 权威统计：NASC 2025 全澳总损失 A$21.8 亿；2024 年 myGov 举报 23,700+ 起、损失 A$400 万。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG: 对短信中声称来自 AusPost/Linkt/myGov 但指向非 `.gov.au`/官方域名的链接实施强阻断；page-tagger: 识别高仿政务与邮政缴费表单。

## 五、一手权威信源

- [Targeting Scams Report 2025 - National Anti-Scam Centre (NASC)](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf)
- [AusPost Official Scam Alerts](https://auspost.com.au/about-us/about-our-site/online-security-scams-fraud/scam-alerts)
- [Linkt Latest Scams & Alerts](https://www.linkt.com.au/help/security/latest-scams)
