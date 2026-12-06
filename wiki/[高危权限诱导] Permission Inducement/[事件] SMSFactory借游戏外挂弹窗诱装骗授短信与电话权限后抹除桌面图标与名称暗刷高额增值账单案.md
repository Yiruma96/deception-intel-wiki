---
title: "[事件] SMSFactory借游戏外挂弹窗诱装骗授短信与电话权限后抹除桌面图标与名称暗刷高额增值账单案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-06"
hop: "Hop-91A"
ui_self_check: "受害者点击游戏修改器或免费影视网页推送弹窗侧载应用并批准短信、电话与管理员权限后，该应用桌面图标与名称彻底消失为空白，直到月底收到数百美元增值话费账单才察觉异常。"
---

# [事件] SMSFactory借游戏外挂弹窗诱装骗授短信与电话权限后抹除桌面图标与名称暗刷高额增值账单案

## 0. §四.4 界面诱骗一句话自检
> 受害者点击游戏修改器或免费影视网页推送弹窗侧载应用并批准短信、电话与管理员权限后，该应用桌面图标与名称彻底消失为空白，直到月底收到数百美元增值话费账单才察觉异常。

## 1. 事件摘要与核心载体
Avast揭露一年内波及逾16.5万名用户的隐蔽扣费木马SMSFactory：通过游戏外挂与免费流媒体站恶意广告及网页推送通知诱导用户侧载伪装解锁工具，安装启动时骗取SMS/MMS收发、CALL_PHONE拨号、通讯录读取乃至创建设备管理员账户权限；获权后新版样本直接抹除桌面图标与应用名称隐藏自身，后台静默高频向高资费增值号码发短信与拨号（年均盗扣话费高达336美元）。

## 2. 端侧交互行为链（4 阶段）
1. 在游戏外挂与免费影视站弹出虚假更新或内容解锁通知诱导下载侧载APK → 2. 启动界面诱导用户一次性点击允许发送短信、拨打电话、读取通讯录及设备管理员权限 → 3. 立即移除Launcher桌面图标并将应用名称置空使机主遗忘其存在且难以在列表中排查 → 4. 后台接收C2指令静默向高额付费短信号码群发消息并拨打增值电话悄然掏空话费余额

## 3. 权威披露原话与界面诱骗信号
> Spreading through malvertising and push alerts on sites offering game hacks or free streaming, SMSFactory tricks users into granting SMS/MMS, CALL_PHONE, and Admin permissions, then removes its app icon and name altogether while racking up to $336 a year in premium charges.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR直接拦截声明空应用标签（Blank Label）、安装后隐藏桌面入口且同时持有SEND_SMS/CALL_PHONE与设备管理员权限的侧载应用。

## 5. 权威一手信源
- [SMSFactory Android Trojan Producing High Costs for Victims - Avast Blog](https://blog.avast.com/smsfactory-android-trojan)
- [Gen Digital Security Advisory: Android Trojan SMSFactory Stealth and Admin Abuse](https://newsroom.gendigital.com/2022-06-01-Avast-Researchers-Warn-Users-of-Android-Trojan-SMSFactory)
