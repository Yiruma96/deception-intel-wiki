---
title: "[事件] Corona Updates疫情动态应用诱导开启通知使用权静默收集五款加密通讯消息案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-04"
hop: "Hop-96A"
ui_self_check: "用户安装提供疫情资讯推送的Corona Updates应用并在初始化引导中开启“通知访问权限”以接收实时警报后，手机上WhatsApp、Telegram、Facebook与Threema弹出的每一条解密消息预览均被后台实时抄送。"
---

# [事件] Corona Updates疫情动态应用诱导开启通知使用权静默收集五款加密通讯消息案

## 0. §四.4 界面诱骗一句话自检
> 用户安装提供疫情资讯推送的Corona Updates应用并在初始化引导中开启“通知访问权限”以接收实时警报后，手机上WhatsApp、Telegram、Facebook与Threema弹出的每一条解密消息预览均被后台实时抄送。

## 1. 事件摘要与核心载体
MITRE ATT&CK Mobile（软件编号S0425，技术编号T1517）收录典型滥用通知预览层绕过端到端加密的安卓间谍软件Corona Updates：攻击者利用公众订阅实时健康预警的需求包装疫情动态应用，诱导用户在系统设置中为其开启NotificationListenerService（通知访问权限）；由于端到端加密通讯软件（WhatsApp、Telegram、Threema、Facebook Messenger）在系统状态栏弹出新消息提醒时已完成明文解密渲染，木马无需攻破各应用沙盒数据库，仅凭合法通知监听回调即可一站式静默采集GSM短信及上述四大加密IM的全部入站消息正文。

## 2. 端侧交互行为链（4 阶段）
1. 以实时追踪感染数据与本地防疫预警为诱饵诱导用户安装Corona Updates应用 → 2. 借“确保及时接收疫情播报与提醒管理”名义引导用户在系统特殊权限页开启通知访问开关 → 3. 驻留NotificationListenerService守护服务，持续捕获状态栏已完成端侧解密的跨应用通知对象 → 4. 按包名精准提取GSM短信、WhatsApp、Telegram、Facebook及Threema消息文本并静默回传远端服务器

## 3. 权威披露原话与界面诱骗信号
> MITRE ATT&CK Mobile（S0425 / T1517）技术档案记载，Corona Updates通过诱导用户授予Android通知监听权限，直接读取状态栏已解密的通知正文，从而低成本窃取来自GSM、WhatsApp、Telegram、Facebook与Threema五类渠道的私密消息。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR对持有NotificationListenerService的新闻资讯与工具类应用实施包名白名单隔离，禁止其读取即时通讯与金融应用通知结构体中的EXTRA_TEXT与EXTRA_BIG_TEXT字段。

## 5. 权威一手信源
- [Corona Updates, Software S0425 - MITRE ATT&CK Mobile](https://attack.mitre.org/software/S0425/)
- [Access Notifications, Technique T1517 - MITRE ATT&CK Mobile](https://attack.mitre.org/techniques/T1517/)
