---
title: "[事件] MacSpy暗网间谍即服务生成无Dock图标伪装应用诱导运行窃取钥匙串剪贴板与屏幕录音案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2017-06"
hop: "Hop-88B"
ui_self_check: "受害者在macOS端双击打开伪装成日常文件或小工具的应用后，Dock栏无任何新图标出现且无报错提示，后台却已开启每数秒截取屏幕、监听麦克风、读取剪贴板与搜刮钥匙串。"
---

# [事件] MacSpy暗网间谍即服务生成无Dock图标伪装应用诱导运行窃取钥匙串剪贴板与屏幕录音案

## 0. §四.4 界面诱骗一句话自检
> 受害者在macOS端双击打开伪装成日常文件或小工具的应用后，Dock栏无任何新图标出现且无报错提示，后台却已开启每数秒截取屏幕、监听麦克风、读取剪贴板与搜刮钥匙串。

## 1. 事件摘要与核心载体
Objective-See记录暗网首个免费加付费分级运营的macOS间谍软件即服务（SaaS）平台MacSpy：租户可将生成的Mach-O木马伪装成任意无害工具或图标诱导目标双击运行；程序配置隐藏属性不在Dock程序坞暴露存在，注册LaunchAgents持久化后通过Tor网络回传每数秒抓取的桌面屏幕截图、前置摄像头照片、环境麦克风录音、键盘击键记录、剪贴板内容及iCloud钥匙串文件。

## 2. 端侧交互行为链（4 阶段）
1. 暗网MaaS门户一键生成伪装成普通Mac应用或文档图标的定制MacSpy安装包投递目标 → 2. 受害者双击运行伪装程序后应用以无Dock图标隐藏模式在后台静默启动 → 3. 修改系统防火墙与睡眠策略并在用户LaunchAgents目录建立持久化自启配置 → 4. 经Tor洋葱通道持续窃取屏幕截图、摄像头抓拍、麦克风录音、全局按键与Keychain数据

## 3. 权威披露原话与界面诱骗信号
> MacSpy was offered on the dark web via a malware-as-a-service model as a macOS spyware backdoor that hides from the Dock while capturing webcam photos, microphone audio, screenshots, keystrokes, and Keychain data.

## 4. 3B Agent 端侧防御与检测要点
依托macOS TCC隐私框架与端侧HSDR实时拦截无Dock图标（LSUIElement）未签名用户态进程同时发起屏幕捕获、音频录制、全局CGEventTap监听击键与Tor外联。

## 5. 权威一手信源
- [Mac Malware of 2017: MacSpy Spyware-as-a-Service Technical Analysis](https://objective-see.org/blog/blog_0x25.html)
