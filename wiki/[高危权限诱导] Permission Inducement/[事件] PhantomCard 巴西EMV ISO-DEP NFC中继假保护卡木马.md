---
title: "[事件] PhantomCard 巴西EMV ISO-DEP NFC中继假保护卡木马"
category: "高危权限诱导"
hop: "Hop 22A"
active_period: "2025"
region: "巴西"
target_os: "Android"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 22A"
---

# [事件] PhantomCard 巴西EMV ISO-DEP NFC中继假保护卡木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2025 ｜ **主要波及地区**：巴西 ｜ **目标端侧**：Android ｜ **关联组织/家族**：巴西本土金融木马团伙

## 一、事件核心摘要

ThreatFabric 披露活跃于巴西的 NFC 中继木马 PhantomCard，伪装成银行“卡片安全保护工具（`Proteção Cartões`）”，捕获受害者实体 EMV 卡 ISO-DEP 通信与 PIN 码并实时中继至欺诈者终端盗刷。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 假冒银行客服推销保护工具：通过社工联系受害者，声称需安装官方 `Proteção Cartões` 应用防范盗刷。
- 2. 诱导安装并输入 PIN：受害者安装恶意 APK（如 `com.nfupay.s145`）并在界面输入银行卡密码。
- 3. 贴卡捕获 EMV ISO-DEP 交互：按提示将实体银行卡贴在手机背面，木马实时拦截并转发 EMV NFC 指令。
- 4. 异地终端即时套现：远端攻击者利用中继信号在实体 POS 机或 ATM 机完成非接支付与取现。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 伪装名：`Proteção Cartões`；包名：`com.nfupay.s145`；SHA-256：`a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f`。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截未知应用在采集 4-6 位数字密码后立即激活 `IsoDep` NFC 会话的组合行为。

## 五、一手权威信源

- [PhantomCard: New NFC-driven Android malware emerging in Brazil - ThreatFabric](https://www.threatfabric.com/blogs/phantomcard-new-nfc-driven-android-malware-emerging-in-brazil)
