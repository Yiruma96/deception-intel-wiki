---
title: "[APT] HenBox间谍木马伪装安卓系统设置与小米插件及免费VPN并装入真应用掩护窃取通话录音案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "中亚与东南亚"
date: "2018-03"
hop: "Hop-87B"
ui_self_check: "受害者安装伪装成Android系统更新或免费VPN的应用包后，安装器在后台同时拉起正版VPN应用界面供正常使用，自身则隐藏图标索取相机麦克风与去电监听权限。"
---

# [APT] HenBox间谍木马伪装安卓系统设置与小米插件及免费VPN并装入真应用掩护窃取通话录音案

## 0. §四.4 界面诱骗一句话自检
> 受害者安装伪装成Android系统更新或免费VPN的应用包后，安装器在后台同时拉起正版VPN应用界面供正常使用，自身则隐藏图标索取相机麦克风与去电监听权限。

## 1. 事件摘要与核心载体
Palo Alto Unit 42披露定向间谍家族HenBox专门伪装成VPN客户端、Android系统服务及小米MIUI系统插件分发；为彻底消除受害者怀疑，部分样本在用户安装授权后会自动释放并安装对应的正版VPN应用供用户正常交互，而HenBox主模块隐藏桌面图标，静默调用摄像头麦克风并专门监控窃取86区号外呼电话与主流即时通讯数据。

## 2. 端侧交互行为链（4 阶段）
1. 在第三方渠道分发伪装成免费VPN加速、系统更新与手机厂商插件的安卓安装包 → 2. 用户点击安装并授予通讯、定位与音视频权限时同步释放打开正版VPN应用掩人耳目 → 3. 恶意组件伪装系统包名隐藏自身桌面图标使受害者误以为仅安装了正版工具 → 4. 后台驻留监听特定国家区号外呼通话记录并静默调用摄像头与麦克风采集敏感通讯

## 3. 权威披露原话与界面诱骗信号
> HenBox masquerades as apps such as VPN and Android system apps and often installs legitimate versions of these apps along with HenBox to trick users into thinking they downloaded the legitimate app while accessing cameras, microphone, and outgoing calls.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR识别捆绑正版第三方APK进行双包释放掩护、伪装系统命名空间隐藏图标并监听外呼广播的APT间谍驻留模式。

## 5. 权威一手信源
- [HenBox: The Chickens Come Home to Roost](https://unit42.paloaltonetworks.com/unit42-henbox-chickens-come-home-roost/)
