---
title: "[事件] BusyGasper安卓间谍木马诱导权限绕过Doze休眠并采集触控坐标与传感器快照窃取聊天密码案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "俄语区与全球"
date: "2018-08"
hop: "Hop-94A"
ui_self_check: "受害者被诱导安装伪装系统组件的应用并批准基础与悬浮监控权限后，木马绕过Doze省电休眠监听设备运动传感器，并在每次手指点击屏幕时抓拍点击局部截图匹配推算输入字符。"
---

# [事件] BusyGasper安卓间谍木马诱导权限绕过Doze休眠并采集触控坐标与传感器快照窃取聊天密码案

## 0. §四.4 界面诱骗一句话自检
> 受害者被诱导安装伪装系统组件的应用并批准基础与悬浮监控权限后，木马绕过Doze省电休眠监听设备运动传感器，并在每次手指点击屏幕时抓拍点击局部截图匹配推算输入字符。

## 1. 事件摘要与核心载体
卡巴斯基披露具备近百条控制指令的隐蔽安卓间谍木马BusyGasper：诱导用户安装授予权限后主动绕过Android Doze省电冻结，不仅窃取WhatsApp、Viber与Facebook聊天记录及监听机身运动传感器，更采用独特的坐标截屏键盘记录法——每当用户点击屏幕即截取触控坐标局部图像并与硬编码键位比对还原密码。

## 2. 端侧交互行为链（4 阶段）
1. 诱导目标侧载多组件伪装应用并在启动阶段批准存储、悬浮与后台运行权限 → 2. 绕过系统Doze休眠限制常驻后台并注册运动传感器监听器感知机主持机状态 → 3. 捕获每次屏幕点击事件坐标并截取触控点周边画面推算还原用户输入的敏感字符 → 4. 窃取WhatsApp、Viber聊天数据并通过FTP与攻击者邮箱文件夹双向同步指令载荷

## 3. 权威披露原话与界面诱骗信号
> 卡巴斯基与MITRE披露显示，BusyGasper绕过Doze省电机制监听运动传感器，并通过记录每次点击屏幕的物理坐标及局部区域截屏来还原按键内容，同时窃取主流即时通讯消息。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR层阻断非辅助工具高频关联触控事件坐标触发局部屏幕抓图及后台静默登录外部邮箱拉取附件载荷的行为。

## 5. 权威一手信源
- [BusyGasper: The Unfriendly Android Spy with Sensor & Tap-Coordinate Keylogging - Securelist](https://securelist.com/busygasper-the-unfriendly-spy/87627/)
- [MITRE ATT&CK Mobile T1513: BusyGasper Tap-Area Screenshot Capture](https://attack.mitre.org/techniques/T1513/)
