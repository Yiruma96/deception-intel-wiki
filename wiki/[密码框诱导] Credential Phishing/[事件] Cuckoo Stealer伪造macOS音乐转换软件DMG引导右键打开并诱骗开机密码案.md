---
title: "[事件] Cuckoo Stealer伪造macOS音乐转换软件DMG引导右键打开并诱骗开机密码案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2024-04"
hop: "Hop-69B"
ui_self_check: "受害者在流媒体音乐转换与清理工具下载页获取DMG安装包后，按挂载窗口说明右键点击打开无签名程序，并在需要访问系统设置的伪造密码弹窗中输入管理员密码导致钥匙串与钱包被窃。"
---

# [事件] Cuckoo Stealer伪造macOS音乐转换软件DMG引导右键打开并诱骗开机密码案

## 0. §四.4 界面诱骗一句话自检
> 受害者在流媒体音乐转换与清理工具下载页获取DMG安装包后，按挂载窗口说明右键点击打开无签名程序，并在需要访问系统设置的伪造密码弹窗中输入管理员密码导致钥匙串与钱包被窃。

## 1. 事件摘要与核心载体
Cuckoo Stealer伪装成在线音乐转换器与系统清理工具分发DMG镜像，界面指示用户右键点击图标选择打开绕过拦截，前台启动正常应用掩护，后台循环弹出谎称需要访问系统设置的伪造密码框骗取开机密码与目录权限。

## 2. 端侧交互行为链（4 阶段）
1. 访问音乐转换或系统清理工具页面下载恶意DMG镜像 → 2. 按挂载界面指引右键点击打开应用绕过系统安全拦截 → 3. 弹出需要访问系统设置的伪造密码框与权限窗诱导输入密码 → 4. 校验密码后驻留后台窃取钥匙串、笔记与加密钱包资产

## 3. 权威披露原话与界面诱骗信号
> Normally, macOS applications instruct the user to drag such apps into the /Applications folder. But in this case, it tells the user to right-click on it and click Open.

## 4. 3B Agent 端侧防御与检测要点
切勿从非可信渠道下载流媒体转换或清理工具，遇到要求右键打开绕过拦截且刚启动即索要系统密码的应用应立即终止运行。

## 5. 权威一手信源
- [Malware: Cuckoo Behaves Like Cross Between Infostealer and Spyware - Kandji](https://www.kandji.io/blog/malware-cuckoo-infostealer-spyware)
- [macOS Cuckoo Stealer | Ensuring Detection and Defense - SentinelOne](https://www.sentinelone.com/blog/macos-cuckoo-stealer-ensuring-detection-and-defense-as-new-samples-rapidly-emerge/)
