---
title: "[事件] BlankBot伪装实用工具诱开无障碍并以黑屏更新掩护银行注入窃密"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-52A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "土耳其"
date: "2024-08"
ui_self_check: "受害者在伪装成日常实用工具的App启动弹窗及随后的定制覆盖层中，被“应用正常运行需要无障碍权限，请授予权限”的提示及高仿银行页面诱导，开启无障碍与第三方安装权限并输入银行卡号、CVV及设备解锁图案。"
tags:
  - "Hop-52A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] BlankBot伪装实用工具诱开无障碍并以黑屏更新掩护银行注入窃密

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装成日常实用工具的App启动弹窗及随后的定制覆盖层中，被“应用正常运行需要无障碍权限，请授予权限”的提示及高仿银行页面诱导，开启无障碍与第三方安装权限并输入银行卡号、CVV及设备解锁图案。

## 1. 事件摘要与核心载体
Intel 471 披露针对土耳其安卓用户的 BlankBot 银行木马：伪装日常实用工具并隐藏桌面图标，首次启动弹窗谎称正常运行需无障碍权限，获批后展示全屏黑屏“应用正在更新”假象掩护后台自动提权，并动态注入定制银行卡与锁屏图案钓鱼层。

## 2. 端侧交互行为链（4 阶段）
1. 侧载安装伪装实用工具 APK 并利用会话安装器诱导允许第三方来源安装 → 2. 隐藏图标并弹窗提示“App needs Accessibility permission to run properly”诱开无障碍 → 3. 展示全屏黑色“正在更新”遮罩掩护后台自动点击获取录屏与设备管理权限 → 4. 动态弹出嵌有银行徽标的信用卡输入组件与图案锁覆盖层窃取卡密。

## 3. 权威披露原话与界面诱骗信号
> Welcome! App needs Accessibility permission to run properly. Please give accessibility permission!

## 4. 3B Agent 端侧防御与检测要点
page-tagger 识别隐藏桌面图标后索取无障碍权限及全屏黑屏“正在更新”遮罩页特征；3B Agent 监控遮罩层下静默派发无障碍点击手势自动审批系统权限弹窗的行为。

## 5. 权威一手信源
- [Intel 471: BlankBot Android Banking Trojan Analysis](https://www.intel471.com/blog/blankbot-a-new-android-banking-trojan-with-screen-recording-keylogging-and-remote-control-capabilities)
