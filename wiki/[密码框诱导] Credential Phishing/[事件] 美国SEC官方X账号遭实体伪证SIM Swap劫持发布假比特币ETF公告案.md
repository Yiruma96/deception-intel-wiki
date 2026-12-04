---
title: "[事件] 美国SEC官方X账号遭实体伪证SIM Swap劫持发布假比特币ETF公告案"
category: "密码框诱导"
hop: "Hop 31A"
active_period: "2024-01 – 2025-05"
region: "美国（阿拉巴马州 / 华盛顿特区）"
target_os: "运营商门店 SIM 换卡 / 短信重置码 / X 账号"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 31A"
---

# [事件] 美国SEC官方X账号遭实体伪证SIM Swap劫持发布假比特币ETF公告案

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2024-01 – 2025-05 ｜ **主要波及地区**：美国（阿拉巴马州 / 华盛顿特区） ｜ **目标端侧**：运营商门店 SIM 换卡 / 短信重置码 / X 账号 ｜ **关联组织/家族**：Eric Council Jr. 及同伙（判刑 14 个月）

## 一、事件核心摘要

美国司法部（DOJ 2025-05）通报：Eric Council Jr. 使用便携制证机伪造受害者实体身份证，在阿拉巴马州 AT&T 门店成功骗取 SIM 换卡并购新 iPhone 截获 `@SECGov` 绑定短信重置码，同伙发假比特币 ETF 获批推文致 BTC 瞬时暴涨超 $1,000 后暴跌超 $2,000。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 信息收集与便携机伪造 ID：获取 `@SECGov` 管理员身份信息并用便携式制证打印机制作假身份证。
- 2. 线下门店社工骗取换卡：持假证赴 AT&T 门店冒充机主补办 SIM 卡并现场购入新 iPhone 激活。
- 3. 截获短信验证码接管账号：在新手机上接收 X 平台密码重置短信，迅速移交同伙登录。
- 4. 发布虚假监管公告操纵币价：以官方口吻发布假比特币 ETF 获批推文引发加密市场剧烈波动。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 主犯判刑 14 个月；引发 BTC 瞬间波动超 $1,000（澄清后回落超 $2,000）。

## 四、一手权威报告逐字原话

> Council used his portable ID card printer to create a physical ID which he used to impersonate the victim at an AT&T store in Huntsville, Alabama.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- 端侧防御启示：高价值金融与官方账号必须强制禁用 SMS 短信找回，全面切换硬件安全密钥（FIDO2）。

## 六、一手权威信源

- [Alabama Man Sentenced in Hack of SEC X Account - DOJ (2025-05)](https://www.justice.gov/usao-dc/pr/alabama-man-sentenced-hack-sec-x-account-spiked-value-bitcoin)
- [FBI Arrests Alabama Man in January 2024 SEC X Hack - DOJ](https://www.justice.gov/usao-dc/pr/fbi-arrests-alabama-man-january-2024-sec-x-hack-spiked-value-bitcoin)
