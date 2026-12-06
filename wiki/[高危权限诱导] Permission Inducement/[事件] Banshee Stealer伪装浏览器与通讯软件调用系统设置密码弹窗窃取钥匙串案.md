---
title: "[事件] Banshee Stealer伪装浏览器与通讯软件调用系统设置密码弹窗窃取钥匙串案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-08"
hop: "Hop-82A"
ui_self_check: "受害者在伪装浏览器或通讯客户端弹出的本地化osascript密码对话框界面，被启动应用需更新系统设置的话术误导，诱导输入管理员开机密码并交出钥匙串与受保护目录访问权。"
---

# [事件] Banshee Stealer伪装浏览器与通讯软件调用系统设置密码弹窗窃取钥匙串案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装浏览器或通讯客户端弹出的本地化osascript密码对话框界面，被启动应用需更新系统设置的话术误导，诱导输入管理员开机密码并交出钥匙串与受保护目录访问权。

## 1. 事件摘要与核心载体
Banshee木马伪装浏览器与通讯软件安装器，先静音音频再弹出谎称需更新系统设置的osascript密码窗，经dscl验密后解密钥匙串与钱包。

## 2. 端侧交互行为链（4 阶段）
1. 诱导下载伪装成主流浏览器或通讯软件的磁盘映像安装器 → 2. 检测系统首选语言环境并调用脚本静默关闭主机扬声器音量 → 3. 弹出谎称启动应用需更新系统设置的osascript密码框并经dscl验密 → 4. 解密登录钥匙串并搜刮桌面文稿与上百款浏览器钱包扩展

## 3. 权威披露原话与界面诱骗信号
> The malware creates an Osascript password prompt with a dialog saying that to launch the application, you need to update the system settings. Please enter your password.

## 4. 3B Agent 端侧防御与检测要点
拦截未签名进程静音系统音量后释放临时脚本调用osascript索密并联动dscl验密的行为。

## 5. 权威一手信源
- [Beyond the wail: deconstructing the BANSHEE infostealer - Elastic Security Labs](https://www.elastic.co/security-labs/threat-command/beyond-the-wail)
- [Banshee: The Stealer That Stole Code From MacOS XProtect - Check Point Research](https://research.checkpoint.com/2025/banshee-macos-stealer-that-stole-code-from-macos-xprotect/)
