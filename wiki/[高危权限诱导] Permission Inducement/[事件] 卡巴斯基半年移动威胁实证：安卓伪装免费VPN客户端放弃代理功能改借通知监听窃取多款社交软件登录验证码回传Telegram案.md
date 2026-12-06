---
title: "[事件] 卡巴斯基半年移动威胁实证：安卓伪装免费VPN客户端放弃代理功能改借通知监听窃取多款社交软件登录验证码回传Telegram案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-09"
hop: "Hop-110A"
ui_self_check: "受害者下载安装声称提供加密翻墙与隐私加速的免费VPN客户端，界面诱导开启系统通知使用权（Notification Access）以“显示连接状态”，实则根本不提供VPN隧道而是专职偷取社交软件验证码发往Telegram机器人。"
---

# [事件] 卡巴斯基半年移动威胁实证：安卓伪装免费VPN客户端放弃代理功能改借通知监听窃取多款社交软件登录验证码回传Telegram案

## 0. §四.4 界面诱骗一句话自检
> 受害者下载安装声称提供加密翻墙与隐私加速的免费VPN客户端，界面诱导开启系统通知使用权（Notification Access）以“显示连接状态”，实则根本不提供VPN隧道而是专职偷取社交软件验证码发往Telegram机器人。

## 1. 事件摘要与核心载体
Kaspersky 发布的 2025 上半年全球移动威胁统计报告（指出安卓攻击量同比上升 `29%`、环比激增 `48%`）专门披露了一类极具隐蔽性的伪 VPN 账号劫持变种：与传统真假混用或拉起代理隧道的 VPN 木马不同，该虚假 VPN 客户端在安装后**根本不提供所宣称的加密隧道服务**，而是利用用户对 VPN 工具“需在状态栏常驻显示网络监控通知”的心理预期，诱导授予安卓系统通知监听权限（`NotificationListenerService` / Notification Access），专门蹲守并截获来自各类主流即时通讯与社交网络应用推送的一次性登录验证码（OTP），第一时间通过内置 Telegram Bot 自动外泄给攻击者实现跨平台社交账号接管。

## 2. 端侧交互行为链（4 阶段）
1. **L0 免费加速与隐私保护VPN诱饵安装**：以免费高速 VPN 客户端形象吸引用户下载安装，规避常规金融类关键词警惕。
2. **L1 借状态栏显示名义诱导开启通知监听**：在初始化连接界面诱导用户前往系统设置开启“通知使用权（Notification Access）”，包装为连接状态提醒与断线重连依赖。
3. **L3 零隧道空壳后台蹲守社交OTP推送**：不建立真实加密 VPN 通道，持续监听状态栏中来自 WhatsApp、Telegram、主流社交及邮箱应用的动态登录验证码通知。
4. **L4 Telegram机器人秒级回传完成撞库接管**：将截获的 OTP 实时推送至攻击者 Telegram Bot，配合撞库凭据完成多款社交与通讯账号劫持。

## 3. 权威披露原话与界面诱骗信号
> 卡巴斯基监测证实，该假 VPN 客户端完全放弃了 VPN 隧道功能，转而借网络工具外衣精准诱导通知监听权限，定向收割各类社交与通讯应用的一次性登录验证码并经 Telegram 机器人秒级回传。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：严查宣称 VPN/加速器却未实现真实 `VpnService` 隧道建立逻辑、反而注册 `NotificationListenerService` 且硬编码 `api.telegram.org/bot` 外发接口的空壳伪装包。
- **page-tagger（页面打标）**：对网络加速/VPN 类应用在连接前引导前往“设备和应用通知（通知使用权）”授权页的跨权限诱骗界面弹出红牌告警。
- **HSDR + 3B Agent**：限制非手表伴侣/非系统同步类应用通过 `NotificationListenerService` 读取社交、短信与认证器应用推送内容。

## 5. 权威一手信源
- [Kaspersky H1 2025 Mobile Threat Report: Fake Android VPN Client Abusing Notification Access to Steal Messenger & Social OTPs via Telegram - Kaspersky](https://www.kaspersky.com/about/press-releases/kaspersky-report-attacks-on-smartphones-increased-in-the-first-half-of-2025)
