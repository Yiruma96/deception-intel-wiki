---
title: "[APT] BouldSpy监控木马植入安卓终端获取录屏与通话音视频权限持续抓取加密聊天截图与视频通话案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "中东"
date: "2023-04"
hop: "Hop-94A"
ui_self_check: "目标人员手机被侧载安装伪装系统服务的监控包并开启屏幕捕获、相机与短信通话权限后，每次打开即时通讯软件聊天或进行视频通话时均被后台静默截屏录像上传。"
---

# [APT] BouldSpy监控木马植入安卓终端获取录屏与通话音视频权限持续抓取加密聊天截图与视频通话案

## 0. §四.4 界面诱骗一句话自检
> 目标人员手机被侧载安装伪装系统服务的监控包并开启屏幕捕获、相机与短信通话权限后，每次打开即时通讯软件聊天或进行视频通话时均被后台静默截屏录像上传。

## 1. 事件摘要与核心载体
Lookout威胁情报团队披露运行逾三年、波及三百余名目标的安卓定向监控工具BouldSpy（以配置类BoulderApplication命名）：通过近源侧载或社工诱导安装并授予屏幕捕获、麦克风、摄像头、定位与短信权限后，程序内置未启用的勒索代码作为烟雾弹干扰归因，核心模块专门在后台对前台社交软件会话实施高频屏幕截图、录制双向视频通话并盗取相册与短信日志。

## 2. 端侧交互行为链（4 阶段）
1. 借特定检查或社工场景在目标Android手机安装伪装后台服务的BouldSpy安装包 → 2. 一次性配置授予屏幕捕获（Screen Capture）、相机拍照、麦克风录音及短信通话记录权限 → 3. 内嵌非活动勒索代码混淆视听，后台C2服务常驻监听即时通讯与音视频应用切换事件 → 4. 在目标浏览私密会话或进行视频通话期间静默抓取屏幕截图与音视频流加密回传

## 3. 权威披露原话与界面诱骗信号
> Lookout与MITRE披露指出，BouldSpy获取设备屏幕捕获与音视频通讯权限后常驻后台，持续截取受害者即时通讯界面对话截图、录制视频通话画面并外传短信及照片。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR定期巡检手机中无合理桌面功能却长期持有MediaProjection/屏幕捕获、录音与开机自启特权的侧载包并向机主发出驻留监控预警。

## 5. 权威一手信源
- [BouldSpy: Android Spyware Capturing Conversation Screenshots and Video Calls - Lookout](https://www.lookout.com/threat-intelligence/article/iranian-spyware-bouldspy)
- [MITRE ATT&CK Mobile T1513: BOULDSPY Screen Capture Procedure](https://attack.mitre.org/techniques/T1513/)
