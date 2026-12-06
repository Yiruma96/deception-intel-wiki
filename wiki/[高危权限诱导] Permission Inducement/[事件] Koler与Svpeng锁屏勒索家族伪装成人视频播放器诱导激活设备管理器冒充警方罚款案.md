---
title: "[事件] Koler与Svpeng锁屏勒索家族伪装成人视频播放器诱导激活设备管理器冒充警方罚款案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧美与全球"
date: "2014-05"
hop: "Hop-83A"
ui_self_check: "受害者在浏览成人站点并运行伪装成专用视频播放解码器的应用时，被观看受限影音需授予管理权限的弹窗话术或点击劫持层诱导，点击激活了系统设备管理器特权。"
---

# [事件] Koler与Svpeng锁屏勒索家族伪装成人视频播放器诱导激活设备管理器冒充警方罚款案

## 0. §四.4 界面诱骗一句话自检
> 受害者在浏览成人站点并运行伪装成专用视频播放解码器的应用时，被观看受限影音需授予管理权限的弹窗话术或点击劫持层诱导，点击激活了系统设备管理器特权。

## 1. 事件摘要与核心载体
Koler等锁屏勒索木马借成人站分发伪装视频播放器应用，诱导激活系统设备管理器特权以禁用卸载按钮，随后弹出假冒当地执法机关指控违法的全屏罚款锁定界面。

## 2. 端侧交互行为链（4 阶段）
1. 成人站点重定向诱导下载伪装专用视频播放器的安卓安装包 → 2. 安装启动时诱导或点击劫持用户激活系统设备管理器特权 → 3. 灰化系统应用卸载按钮阻止常规删除并锁定前台交互界面 → 4. 根据设备定位弹出假冒警方指控浏览违禁内容的全屏罚单索要赎金

## 3. 权威披露原话与界面诱骗信号
> Instead, it asks you to help it grab a tight hold of your device, by popping up pretending to be a driver to help you watch x-rated adult videos.

## 4. 3B Agent 端侧防御与检测要点
检测影音娱乐类侧载应用违规申请设备管理器权限并高频置顶全屏视图封锁用户交互的锁机行为。

## 5. 权威一手信源
- [Bitdefender: Koler Android malware demands $300 ransom from its victims](https://www.bitdefender.com/en-us/blog/hotforsecurity/koler-android-malware-demands-300-ransom-from-its-victims)
- [ESET Whitepaper: Android Ransomware - From Android Defender to DoubleLocker](https://web-assets.esetstatic.com/wls/2018/02/Android_Ransomware_From_Android_Defender_to_Doublelocker.pdf)
