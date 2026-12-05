---
title: "[事件] Matrix Push利用网页遮罩诱点浏览器允许通知后向桌面右下角狂推假杀软中毒卡片"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-56B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球桌面与移动浏览器用户"
date: "2025-11"
ui_self_check: "受害者在伪装播放或验证遮罩网页叠加的浏览器原生“显示通知”权限框界面点击“Allow”，导致关闭网页后操作系统右下角仍高频弹出高仿McAfee/系统安全中心“发现病毒”通知卡片诱点钓鱼。"
tags:
  - "Hop-56B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Matrix Push利用网页遮罩诱点浏览器允许通知后向桌面右下角狂推假杀软中毒卡片

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装播放或验证遮罩网页叠加的浏览器原生“显示通知”权限框界面点击“Allow”，导致关闭网页后操作系统右下角仍高频弹出高仿McAfee/系统安全中心“发现病毒”通知卡片诱点钓鱼。

## 1. 事件摘要与核心载体
Malwarebytes 披露新型通知劫持平台 Matrix Push C2：攻击者通过网页遮罩诱导用户点击浏览器原生 `Allow Notifications` 按钮获取 Web Push 持久权限，随后脱离网页生命周期向操作系统原生通知栏推送像素级仿冒 Windows 安全中心、McAfee、PayPal 的中毒与盗刷告警卡片，诱骗用户误当系统弹窗点击进入技术支持诈骗或木马下载页。

## 2. 端侧交互行为链（4 阶段）
1. 诱导落地页利用模糊遮罩与箭头引导用户点击浏览器原生“允许通知”权限框 → 2. 注册后台 Service Worker 建立脱离原标签页存活的持久 Web Push 通道 → 3. 向桌面右下角系统通知中心高频推送带系统/杀软图标的“检测到 5 个木马”假卡片 → 4. 用户误认系统原生安全告警点击卡片跳转假续费或恶意载荷页。

## 3. 权威披露原话与界面诱骗信号
> Granting browser push notifications on the wrong website gives attackers the ability to push out fake error messages or security alerts that look frighteningly real.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体拦截非内容订阅类陌生站点请求 Web Push 权限，并对浏览器派发的系统通知卡片内容执行“仿冒系统杀毒/安全中心警告”语义清洗与自动退订。

## 5. 权威一手信源
- [Malwarebytes: Matrix Push C2 Abuses Browser Notifications for Phishing & Malware](https://www.malwarebytes.com/blog/news/2025/11/matrix-push-c2-abuses-browser-notifications-to-deliver-phishing-and-malware)
