---
title: "McAfee 印度水电缴费仿冒安卓银行木马 WhatsApp 诱骗侧载与 4,918 条短信拦截剖析"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "Android"
subtypes: ["A4", "A5", "A7"]
date: "2024-12-12"
source_vendor: "McAfee Mobile Research"
source_url: "https://www.mcafee.com/blogs/other-blogs/mcafee-labs/a-new-android-banking-trojan-masquerades-as-utility-and-banking-apps-in-india/"
hop: "Hop 240A-240B"
schema_version: "v2.3"
tags: ["高危权限诱导", "Android", "A4", "A5", "A7", "Hop240"]
---

# McAfee 印度水电缴费仿冒安卓银行木马 WhatsApp 诱骗侧载与 4,918 条短信拦截剖析

> **平台**：Android ｜ **高危权限诱导子类**：`A4 / A5 / A7` ｜ **披露日期**：2024-12-12 ｜ **一手来源**：[A New Android Banking Trojan Masquerades as Utility and Banking Apps in India - McAfee](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/a-new-android-banking-trojan-masquerades-as-utility-and-banking-apps-in-india/)（McAfee Mobile Research）

## 1. §0 诱骗环节与行为序列

攻击者通过 WhatsApp 向印度用户发送“燃气/电力账单逾期即将停气断电”的紧急恐吓消息，诱导点击并侧载仿冒公共事业缴费平台（如 PayRup 图标）的恶意 APK；安装后诱导授予短信读取与通知权限，通过仿冒缴费表单窃取银行卡信息并持续拦截银行验证码短信。单次追踪即感染 419 台设备、拦截 4,918 条短信并窃取 623 组银行卡与账户凭证。

- **典型诱饵与交互链**：WhatsApp 燃气停供恐吓话术 -> 诱导侧载仿冒 PayRup 缴费 APK -> 索取 SMS/通知权限并弹出假缴费页 -> 批量拦截 OTP 短信与盗刷银行卡。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 拦截由即时通讯软件外部下载且同时申请 READ_SMS/RECEIVE_SMS、伪装公共事业或缴费品牌图标的非官方签名 APK。 |
| **HSDR（运行时行为检测与阻断）** | 实时监测非官方金融/水电应用在首次运行即高频读取并外传含 OTP 特征短信的行为，立即阻断网络外泄通道。 |
| **page-tagger（界面/语义识别）** | 识别仿冒燃气/水电缴费界面及要求输入完整银行卡号、CVV 与网银密码的非官方表单页面。 |
| **3B Agent（端侧智能体研判与提示）** | 结合 WhatsApp 侧载来源与“即将断气/断电”紧迫性语境，在用户授予短信权限或填写卡号前弹出高危欺诈提醒。 |

## 3. 一手参考来源

- [A New Android Banking Trojan Masquerades as Utility and Banking Apps in India - McAfee](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/a-new-android-banking-trojan-masquerades-as-utility-and-banking-apps-in-india/) — McAfee Mobile Research（2024-12-12）
