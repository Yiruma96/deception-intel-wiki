---
title: "[事件] OtpSteal.a伪装免费VPN客户端弃用隧道功能转而诱导开启NotificationListenerService窃取社交验证码回传Telegram案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-09"
hop: "Hop-102A"
ui_self_check: "受害者下载安装声称提供隐私加速的免费VPN客户端，按启动页“开启安全连接通知监控”引导前往系统设置打开通知使用权（NotificationListenerService）后，软件并未提供任何真实VPN功能，反而后台静默截获所有社交与通讯应用验证码秒传Telegram。"
---

# [事件] OtpSteal.a伪装免费VPN客户端弃用隧道功能转而诱导开启NotificationListenerService窃取社交验证码回传Telegram案

## 0. §四.4 界面诱骗一句话自检
> 受害者下载安装声称提供隐私加速的免费VPN客户端，按启动页“开启安全连接通知监控”引导前往系统设置打开通知使用权（NotificationListenerService）后，软件并未提供任何真实VPN功能，反而后台静默截获所有社交与通讯应用验证码秒传Telegram。

## 1. 事件摘要与核心载体
卡巴斯基在2025年第二季度移动威胁演进报告中披露以免费VPN外衣实施账号接管的木马`OtpSteal.a`：与常规建立虚拟网卡隧道的恶意VPN不同，该应用完全没有实现其宣传的网络加速或隐私保护功能，而是在用户打开应用准备连接节点时弹出前置引导窗，要求在Android系统设置中授予`NotificationListenerService`（通知监听服务）权限；一旦用户点击允许，木马即刻挂钩全局状态栏通知回调，专门从多款主流即时通讯应用与社交网络推送通知中提取一次性登录验证码（OTP），并通过Telegram Bot接口实时转发至攻击者控制的群组完成账号盗取。

## 2. 端侧交互行为链（4 阶段）
1. 将恶意APK包装为界面简洁的免费VPN隐私加速客户端通过第三方渠道与社工链接诱导安装 → 2. 点击连接时弹出前置权限向导，诱导用户在系统设置中开启`NotificationListenerService`通知访问权 → 3. 放弃执行任何真实VPN隧道功能，后台常驻监听即时通讯与社交网络应用弹出的状态栏通知正文 → 4. 正则匹配提取登录与改密一次性验证码（OTP），经内置Telegram Bot API实时外传接管受害者社交账户

## 3. 权威披露原话与界面诱骗信号
> 卡巴斯基Securelist移动威胁报告指出，伪装成免费VPN客户端的OtpSteal.a并未提供宣传的网络功能，而是滥用Notification Listener服务拦截多款即时通讯与社交应用中的OTP验证码并经Telegram机器人发送给攻击者。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG + HSDR层开展“应用声明品类与实际权限组合一致性”核验：凡声称VPN/网络加速工具却未声明或未实际调用`VpnService`，反而强行引导开启`BIND_NOTIFICATION_LISTENER_SERVICE`并直连`api.telegram.org`者直接高危阻断。

## 5. 权威一手信源
- [IT Threat Evolution in Q2 2025 Mobile Statistics: Fake VPN Client OtpSteal.a Abusing Notification Listener - Kaspersky Securelist](https://securelist.com/malware-report-q2-2025-mobile-statistics/117349/)
