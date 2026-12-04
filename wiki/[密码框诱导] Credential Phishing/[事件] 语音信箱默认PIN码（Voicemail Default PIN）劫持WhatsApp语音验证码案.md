---
title: "[事件] 语音信箱默认PIN码（Voicemail Default PIN）劫持WhatsApp语音验证码案"
category: "密码框诱导"
hop: "Hop 31A"
active_period: "2023–2025"
region: "瑞士、欧洲及新加坡等亚太地区"
target_os: "运营商语音信箱 / WhatsApp / 银行语音 OTP"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 31A"
---

# [事件] 语音信箱默认PIN码（Voicemail Default PIN）劫持WhatsApp语音验证码案

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2023–2025 ｜ **主要波及地区**：瑞士、欧洲及新加坡等亚太地区 ｜ **目标端侧**：运营商语音信箱 / WhatsApp / 银行语音 OTP ｜ **关联组织/家族**：零木马语音信箱劫持团伙

## 一、事件核心摘要

瑞士国家网络安全中心（NCSC/BACS）与新加坡 CSA 持续预警：攻击者无需植入任何木马，专门挑深夜受害者关机或熟睡时发起 WhatsApp/银行新设备注册，故意让短信超时触发“语音播报验证码”落入语音信箱，再远程拨入用未改默认 PIN（如手机号后四位）听取 6 位 OTP 接管账号。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 选定夜间关机/熟睡窗口：在受害者无法接听电话的深夜发起 WhatsApp 或银行账号注册验证。
- 2. 迫使切换语音验证码通道：故意令短信验证超时，点击“致电我（Call me）”触发自动语音播报 OTP。
- 3. 无人接听转入语音信箱：系统自动将 6 位语音验证码录音留存在运营商语音信箱中。
- 4. 默认 PIN 远程听码锁死账号：用运营商默认初始密码远程拨入听取验证码，登录后立即开启 2FA 锁死原机主。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 常见默认密码：手机号后四位或运营商通用 0000/1234；零恶意软件依赖。

## 四、一手权威报告逐字原话

> Many voicemail accounts still have a password that has not been changed since it was set up. This means that the default password, e.g. the last four digits of the telephone number, is still valid.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- 3B Agent: 提示用户修改或关闭运营商语音信箱默认 PIN，并在 WhatsApp/Telegram 启用独立两步验证密码。

## 六、一手权威信源

- [Week 32: WhatsApp hacking via voicemail - Swiss NCSC (BACS)](https://www.bacs.admin.ch/en/23w32-en)
- [Protecting Yourself From WhatsApp Hijacking (AD-2020-007) - CSA Singapore](https://www.csa.gov.sg/alerts-and-advisories/advisories/ad-2020-007/)
