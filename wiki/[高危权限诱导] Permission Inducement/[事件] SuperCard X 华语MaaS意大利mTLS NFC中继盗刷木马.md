---
title: "[事件] SuperCard X 华语MaaS意大利mTLS NFC中继盗刷木马"
category: "高危权限诱导"
hop: "Hop 22A"
active_period: "2025"
region: "意大利（华语黑产 MaaS）"
target_os: "Android"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 22A"
---

# [事件] SuperCard X 华语MaaS意大利mTLS NFC中继盗刷木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2025 ｜ **主要波及地区**：意大利（华语黑产 MaaS） ｜ **目标端侧**：Android ｜ **关联组织/家族**：SuperCard X 华语 MaaS 团伙

## 一、事件核心摘要

Cleafy 披露由华语团伙运营的 NFC 中继欺诈即服务（MaaS）家族 SuperCard X，采用 Reader（受害者端，如 `Verifica Carta`）与 Tapper（钱骡端）分离架构，经双向 TLS（mTLS）实时转发银行卡 NFC 数据在意大利 POS/ATM 盗刷。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 短信与电话双重施压：发送伪造银行异常扣款短信，诱使受害者回拨并由假客服引导提高银行卡限额。
- 2. 安装极简 Reader 应用：通过 WhatsApp 发送名为 `Verifica Carta` 的极简恶意 APK（仅请求 NFC 权限以规避杀软）。
- 3. 贴卡采集与 mTLS 转发：诱导将实体卡贴靠手机背面“解锁验证”，Reader 通过 mTLS 加密隧道实时转发 APDU 至钱骡手机。
- 4. Tapper 端即刻盗刷：钱骡端 Tapper 应用模拟该实体卡，在意大利 ATM 机或 POS 终端完成非接触式盗刷。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 样本名：`Verifica Carta`；SHA-256：`2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0`；通信：mTLS 双向认证。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 对仅申请 `NFC` + `INTERNET` 极简权限的未知来源 APK 提高警惕，监控前台引导贴卡与加密流并发。

## 五、一手权威信源

- [SuperCard X: Exposing Chinese-speaker MaaS for NFC relay fraud operation - Cleafy](https://www.cleafy.com/cleafy-labs/supercardx-exposing-chinese-speaker-maas-for-nfc-relay-fraud-operation)
