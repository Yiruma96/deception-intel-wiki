---
title: "[事件] SMS Blaster 车载背包伪基站2G降级绕过运营商注入钓鱼短信案"
category: "密码框诱导"
hop: "Hop 31A"
active_period: "2024–2026"
region: "东南亚（越、泰、马）、欧洲（法、挪）及日本东京银座"
target_os: "Android / iOS 蜂窝基带（2G 降级）"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 31A"
---

# [事件] SMS Blaster 车载背包伪基站2G降级绕过运营商注入钓鱼短信案

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2024–2026 ｜ **主要波及地区**：东南亚（越、泰、马）、欧洲（法、挪）及日本东京银座 ｜ **目标端侧**：Android / iOS 蜂窝基带（2G 降级） ｜ **关联组织/家族**：移动伪基站（SMS Blaster）跨国黑产团伙

## 一、事件核心摘要

Google 安全博客（2024-08）与加拿大网络安全中心通报：不法分子将便携式 `SMS Blaster` 伪基站装入汽车或背包，在闹市（如 2026 年 11 月东京银座首案 2 小时干扰超 1 万部手机）强制将周边 4G/5G 手机降级至无加密 2G 网络，完全绕过运营商反诈防火墙直接注入假银行/政务钓鱼短信。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 闹市车载/背包布设伪基站：在商圈或交通枢纽发射强射频信号诱使周边手机接入。
- 2. 强制降级至无认证 2G 网络：利用旧协议缺陷将 4G/5G 终端降级为缺乏双向认证的 2G 连接。
- 3. 绕过运营商防火墙直注短信：伪造任意官方 Sender ID 直接向终端推送高仿银行/政务钓鱼短信。
- 4. 诱导点击表单窃取金融凭据：受害者信任发件人 ID 点击链接提交银行卡与动态验证码。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 东京银座案单车 2 小时干扰 >10,000 部手机；核心防御：端侧禁用 2G 连接开关。

## 四、一手权威报告逐字原话

> This method to inject messages entirely bypasses the carrier network, thus bypassing all the sophisticated network-based anti-spam and anti-fraud filters.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 监测基带突然从 5G/4G 降级至 2G 且同时收到含短链的银行/政务短信时立即标红拦截，并建议开启“禁用 2G”。

## 六、一手权威信源

- [Keeping your Android device safe from text message fraud (SMS Blaster) - Google Online Security Blog](https://security.googleblog.com/2024/08/keeping-your-android-device-safe-from.html)
- [Protect your devices from SMS blasters (ITSAP.00.104) - Canadian Centre for Cyber Security](https://www.cyber.gc.ca/en/guidance/protect-your-devices-sms-blasters-itsap00104)
