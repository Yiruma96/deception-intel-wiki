---
title: "[事件] Alien安卓银行木马伪装邮政与疫情工具诱导无障碍联动开启通知监听窃取双因素动态码案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲与美日澳"
date: "2020-09"
hop: "Hop-83A"
ui_self_check: "受害者在运行伪装成邮政快递或疫情追踪工具的木马应用时，被物流及健康通知配置提示诱导手动开启无障碍服务，随后被木马自动在设置页勾选授予了NotificationListenerService通知监听与设备管理器权限。"
---

# [事件] Alien安卓银行木马伪装邮政与疫情工具诱导无障碍联动开启通知监听窃取双因素动态码案

## 0. §四.4 界面诱骗一句话自检
> 受害者在运行伪装成邮政快递或疫情追踪工具的木马应用时，被物流及健康通知配置提示诱导手动开启无障碍服务，随后被木马自动在设置页勾选授予了NotificationListenerService通知监听与设备管理器权限。

## 1. 事件摘要与核心载体
Alien木马伪装疫情追踪与邮政服务工具，诱导开启无障碍服务后自动勾选授予通知监听与设备管理器特权，实时嗅探状态栏推送消息并窃取双因素验证器动态口令。

## 2. 端侧交互行为链（4 阶段）
1. 伪装邮政快递与公共服务安卓应用诱导受害者下载运行 → 2. 弹窗诱导手动开启无障碍服务并自动勾选授予NotificationListenerService与设备管理器权限 → 3. 注册状态栏通知嗅探服务截获推送并读取双因素验证器界面节点 → 4. 叠加两百余款金融应用钓鱼层并静默激活远控组件接管设备转账

## 3. 权威披露原话与界面诱骗信号
> This permission is considered “risky”, which means that the user needs to grant it manually in the settings. Malware circumvents this countermeasure by using the Accessibility privileges, performing all necessary UI interaction by itself.

## 4. 3B Agent 端侧防御与检测要点
阻断无障碍服务在系统通知使用权页面自动勾选激活通知监听器的提权链并拦截对身份验证器界面的节点遍历。

## 5. 权威一手信源
- [ThreatFabric: Alien - the story of Cerberus' demise](https://www.threatfabric.com/blogs/alien_the_story_of_cerberus_demise)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Alien_AndroidUpdate_10of10_DEX_USSD_DefaultSMS_92961b73|Android Alien 仿 Android-UPDATE（18 权限内集齐 10/10 满配 DEX 原语：USSD 呼叫转移+默认短信+锁屏实样）]]（`92961b73092e`，`Android`，永久落盘验证）
