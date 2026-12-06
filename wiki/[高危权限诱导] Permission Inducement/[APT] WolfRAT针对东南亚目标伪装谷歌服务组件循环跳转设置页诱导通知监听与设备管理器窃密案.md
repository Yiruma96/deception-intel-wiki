---
title: "[APT] WolfRAT针对东南亚目标伪装谷歌服务组件循环跳转设置页诱导通知监听与设备管理器窃密案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "泰国与东南亚"
date: "2020-05"
hop: "Hop-83A"
ui_self_check: "受害者在运行伪装成谷歌系统服务或播放插件更新的应用时，若未授齐权限即被强制循环拉起系统应用设置界面，在系统组件正常运行提示诱导下手动批准了NotificationListenerService通知访问与设备管理器特权。"
---

# [APT] WolfRAT针对东南亚目标伪装谷歌服务组件循环跳转设置页诱导通知监听与设备管理器窃密案

## 0. §四.4 界面诱骗一句话自检
> 受害者在运行伪装成谷歌系统服务或播放插件更新的应用时，若未授齐权限即被强制循环拉起系统应用设置界面，在系统组件正常运行提示诱导下手动批准了NotificationListenerService通知访问与设备管理器特权。

## 1. 事件摘要与核心载体
攻击者向泰国等东南亚安卓用户投放伪装谷歌服务组件的WolfRAT远控，循环跳转系统设置页诱导授予通知监听与设备管理器权限，持续劫持加密社交状态栏消息。

## 2. 端侧交互行为链（4 阶段）
1. 借助本土化诱饵域名分发伪装谷歌服务组件的WolfRAT安卓应用 → 2. 检测未授权时循环拉起系统设置页诱导开启设备管理器与通知访问权限 → 3. 挂载NotificationListener服务并结合后台进程检测监控即时通讯活动 → 4. 截取WhatsApp、Line与Messenger状态栏通知及屏幕录像回传控制端

## 3. 权威披露原话与界面诱骗信号
> The malware will start the main service if all the requested permissions and the device admin privileges are granted. Otherwise, it will launch an ACTION_APPLICATION_SETTINGS intent trying to trick the user to grant the permissions.

## 4. 3B Agent 端侧防御与检测要点
识别仿冒谷歌服务包名的未签名应用循环发送系统设置跳转意图以强制索取通知访问与设备管理器权限的行为。

## 5. 权威一手信源
- [Cisco Talos: The wolf is back (WolfRAT)](https://blog.talosintelligence.com/the-wolf-is-back/)
