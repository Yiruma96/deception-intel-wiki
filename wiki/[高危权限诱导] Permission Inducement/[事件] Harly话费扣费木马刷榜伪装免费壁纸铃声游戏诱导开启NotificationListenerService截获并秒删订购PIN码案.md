---
title: "[事件] Harly话费扣费木马刷榜伪装免费壁纸铃声游戏诱导开启NotificationListenerService截获并秒删订购PIN码案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球新兴市场（东南亚与拉美）"
date: "2025-03"
hop: "Hop-101A"
ui_self_check: "用户从应用商店下载五星好评的免费壁纸、铃声或休闲游戏并按功能提示授予通知使用权后，手机在毫无感知且无任何扣费短信提醒的情况下被后台自动批量订购高额包月增值服务。"
---

# [事件] Harly话费扣费木马刷榜伪装免费壁纸铃声游戏诱导开启NotificationListenerService截获并秒删订购PIN码案

## 0. §四.4 界面诱骗一句话自检
> 用户从应用商店下载五星好评的免费壁纸、铃声或休闲游戏并按功能提示授予通知使用权后，手机在毫无感知且无任何扣费短信提醒的情况下被后台自动批量订购高额包月增值服务。

## 1. 事件摘要与核心载体
HUMAN Security旗下Satori威胁情报团队追踪持续演进的Android话费欺诈木马家族Harly：黑产利用机器人农场人为刷高下载量与好评率，将木马伪装成合法壁纸、铃声与休闲游戏上架分发；受害者安装并按应用内个性化设置提示开启`NotificationListenerService`（通知使用权）后，木马即在后台静默切入移动数据网络访问运营商付费订阅页、自动注入JavaScript脚本点击订购，并在运营商下发订阅确认PIN码通知的瞬间由通知监听服务实时提取验证码完成扣费闭环，同时立即清除隐藏该条通知使机主全程零察觉。

## 2. 端侧交互行为链（4 阶段）
1. 利用机器人刷量与高分评价包装免费壁纸、铃声及小游戏应用诱导普通用户下载安装 → 2. 借主题通知或来电提醒等合理功能名义诱导用户在系统设置中开启`NotificationListenerService`通知使用权 → 3. 后台静默在隐藏WebView执行C2下发的JavaScript脚本发起运营商直接话费代扣（DCB/WAP）增值业务订购 → 4. 实时拦截提取状态栏弹出的订购确认PIN码自动回填完成扣费，并瞬间调用通知消除接口抹除扣费提醒痕迹

## 3. 权威披露原话与界面诱骗信号
> HUMAN Satori团队披露，刷量伪装为壁纸铃声游戏的Harly木马内置NotificationListenerService专门读取付费订阅PIN码并立即隐藏通知消息，配合后台执行JavaScript在用户完全无感知下自动完成周期性扣费订购。

## 4. 3B Agent 端侧防御与检测要点
在SG + HSDR层对壁纸、铃声、单机游戏申请`BIND_NOTIFICATION_LISTENER_SERVICE`且后台并发存在蜂窝网络隐藏WebView注入JS与高频`cancelNotification`消隐操作的行为执行强拦截。

## 5. 权威一手信源
- [Satori Perspectives: Tracking the Ongoing Evolution of Harly Trojan Android Fraud - HUMAN Security](https://www.humansecurity.com/learn/blog/satori-perpectives-tracking-the-ongoing-evolution-of-harly-trojan-android-fraud/)
