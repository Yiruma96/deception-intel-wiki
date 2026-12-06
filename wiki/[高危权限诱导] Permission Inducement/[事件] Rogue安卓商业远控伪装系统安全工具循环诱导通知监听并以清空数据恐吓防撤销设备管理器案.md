---
title: "[事件] Rogue安卓商业远控伪装系统安全工具循环诱导通知监听并以清空数据恐吓防撤销设备管理器案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球与印度"
date: "2021-01"
hop: "Hop-83A"
ui_self_check: "受害者在打开伪装成系统设置或安全防护工具的应用时，被反复弹出的权限缺失提示诱导授予了NotificationListenerService通知监听、无障碍与设备管理器权限，且尝试撤销管理权限时被清空全部数据恐吓弹窗劝退。"
---

# [事件] Rogue安卓商业远控伪装系统安全工具循环诱导通知监听并以清空数据恐吓防撤销设备管理器案

## 0. §四.4 界面诱骗一句话自检
> 受害者在打开伪装成系统设置或安全防护工具的应用时，被反复弹出的权限缺失提示诱导授予了NotificationListenerService通知监听、无障碍与设备管理器权限，且尝试撤销管理权限时被清空全部数据恐吓弹窗劝退。

## 1. 事件摘要与核心载体
商业远控家族Rogue伪装系统辅助工具，循环弹窗诱导授予通知监听与设备管理器权限后隐藏桌面图标，利用清空数据恐吓提示阻止撤权并后台窃取状态栏消息。

## 2. 端侧交互行为链（4 阶段）
1. 伪装系统设置或安全防护工具诱导用户安装运行Rogue安卓应用 → 2. 循环弹窗强制索取NotificationListenerService、无障碍服务及设备管理器特权 → 3. 隐藏桌面图标并在设备管理器停用界面弹出清空全部数据恐吓文案防卸载 → 4. 独立解析十余款社交与邮件应用的通知消息并上传至云端数据库

## 3. 权威披露原话与界面诱骗信号
> When Rogue successfully gains all of the required permissions (if all of the required permissions are not granted, it will repeatedly ask the user to grant the missing permissions), it hides its icon as a camouflage defense, making sure it will not be easy to get rid of it.

## 4. 3B Agent 端侧防御与检测要点
检测应用集齐通知监听与设备管理器权限后立即隐藏桌面图标及在设备管理停用回调中展示虚假擦除警告的行为。

## 5. 权威一手信源
- [Check Point Research: Going Rogue - a Mastermind behind Android Malware Returns with a New RAT](https://research.checkpoint.com/2021/going-rogue-a-mastermind-behind-android-malware-returns-with-a-new-rat/)
