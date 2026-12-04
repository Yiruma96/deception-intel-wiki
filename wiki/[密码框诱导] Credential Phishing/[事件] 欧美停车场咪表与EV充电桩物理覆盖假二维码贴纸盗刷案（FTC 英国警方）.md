---
title: "[事件] 欧美停车场咪表与EV充电桩物理覆盖假二维码贴纸盗刷案（FTC/英国警方）"
category: "密码框诱导"
hop: "Hop 31A"
active_period: "2024–2026"
region: "美国、英国及欧洲多国公共停车场与充电站"
target_os: "iOS / Android 摄像头扫码 / 移动浏览器"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 31A"
---

# [事件] 欧美停车场咪表与EV充电桩物理覆盖假二维码贴纸盗刷案（FTC/英国警方）

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2024–2026 ｜ **主要波及地区**：美国、英国及欧洲多国公共停车场与充电站 ｜ **目标端侧**：iOS / Android 摄像头扫码 / 移动浏览器 ｜ **关联组织/家族**：线下物理 Quishing 贴纸诈骗团伙

## 一、事件核心摘要

FTC（2026-09）与英国 Action Fraud 数据显示，2024 年英国二维码诈骗翻倍至 1,386 起、2024–2025 年度 784 起 Quishing 致损 £350 万英镑：犯罪分子在公共咪表与电动车充电桩原码上精准粘贴假二维码，甚至辅以信号干扰逼车主弃用官方 App 扫码填卡盗刷或绑隐蔽月费订阅。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 物理覆盖粘贴假二维码：在停车场咪表与 EV 充电桩原官方二维码上贴满高度逼真的伪造贴纸。
- 2. 借急于缴费或信号干扰诱扫：车主赶时间（或官方 App 被干扰加载缓慢）被迫直接手机扫码付款。
- 3. 高仿缴费页套取卡密与 CVV：跳转至仿冒停车缴费站采集银行卡号、CVV 与账单地址（二次尝试才跳真站掩饰）。
- 4. 盗刷与隐蔽月度订阅扣费：后台即时盗刷卡片或悄悄绑定高额循环扣费订阅。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 英国 Action Fraud：2024 年 1,386 起（同比翻倍+），2024-04 至 2025-04 造成 £350 万英镑损失。

## 四、一手权威报告逐字原话

> People have reported scammers covering up legit QR codes on parking meters with a QR code of their own. If you scan that scammy QR code, it could take you to a fake site designed to steal your money, your personal information, or both.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG/page-tagger: 对线下扫码跳转的新注册停车/充电缴费域名（非官方 App 或已知缴费平台域）弹出强拦截。

## 六、一手权威信源

- [See a QR code parked somewhere? Don't scan it…yet! - FTC Consumer Advice (2026-09)](https://consumer.ftc.gov/consumer-alerts/2026/09/see-qr-code-parked-somewhere-dont-scan-ityet)
- ['Pay here': the QR code 'quishing' scam targeting drivers - The Guardian](https://www.theguardian.com/money/2025/may/25/qr-code-scam-what-is-quishing-drivers-app-phone-parking-payment)
