---
title: "[事件] BlankBot安卓银行木马伪装实用工具诱导开启无障碍与MediaProjection录屏投射黑屏遮罩盗刷案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "土耳其与欧洲"
date: "2024-08"
hop: "Hop-81B"
ui_self_check: "受害者在伪装实用工具弹出的系统设置与MediaProjection屏幕录制立即开始确认框中，被启用系统辅助组件话术诱导开启无障碍服务与实时录屏权限。"
---

# [事件] BlankBot安卓银行木马伪装实用工具诱导开启无障碍与MediaProjection录屏投射黑屏遮罩盗刷案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装实用工具弹出的系统设置与MediaProjection屏幕录制立即开始确认框中，被启用系统辅助组件话术诱导开启无障碍服务与实时录屏权限。

## 1. 事件摘要与核心载体
Intel 471披露BlankBot安卓银行木马伪装实用工具应用，诱导开启无障碍服务与MediaProjection屏幕录制权限，叠加定制网银注入页与锁屏遮罩实时控屏盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 诱导土耳其等地区用户侧载伪装实用工具图标的BlankBot安卓安装包 → 2. 首屏弹出定制提示诱导用户前往系统设置开启无障碍服务并点击确认MediaProjection录屏弹窗 → 3. 通过WebSocket长连接实时回传屏幕画面、按键记录与锁屏图案 → 4. 动态注入定制银行卡采集界面并遮挡后台自动化网银转账操作

## 3. 权威披露原话与界面诱骗信号
> Like many other Android banking trojans, BlankBot also abuses accessibility services to obtain complete control of infected devices.

## 4. 3B Agent 端侧防御与检测要点
关联阻断侧载工具类应用连续索取无障碍控制与MediaProjection全屏录制并建立WebSocket实时远控的行为链。

## 5. 权威一手信源
- [BlankBot - a new Android banking trojan with screen recording, keylogging and remote control capabilities | Intel 471](https://www.intel471.com/blog/blankbot-a-new-android-banking-trojan-with-screen-recording-keylogging-and-remote-control-capabilities)
- [New BlankBot Android Trojan Can Steal User Data - SecurityWeek](https://www.securityweek.com/new-blankbot-android-trojan-can-steal-user-data/)
