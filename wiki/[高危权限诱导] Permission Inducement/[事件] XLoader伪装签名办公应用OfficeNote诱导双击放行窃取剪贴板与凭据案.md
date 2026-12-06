---
title: "[事件] XLoader伪装签名办公应用OfficeNote诱导双击放行窃取剪贴板与凭据案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-08"
hop: "Hop-84A"
ui_self_check: "受害者在挂载办公软件磁盘映像后的访达窗口与系统首次运行确认界面中，被带有开发者签名的办公笔记工具名称及故障报错弹窗迷惑，点击确认放行程序运行并赋予用户态执行权限。"
---

# [事件] XLoader伪装签名办公应用OfficeNote诱导双击放行窃取剪贴板与凭据案

## 0. §四.4 界面诱骗一句话自检
> 受害者在挂载办公软件磁盘映像后的访达窗口与系统首次运行确认界面中，被带有开发者签名的办公笔记工具名称及故障报错弹窗迷惑，点击确认放行程序运行并赋予用户态执行权限。

## 1. 事件摘要与核心载体
XLoader木马借苹果开发者签名伪装办公笔记应用磁盘映像，诱导职场用户双击放行并弹出虚假报错掩护，后台注册启动项持续监听剪贴板与窃取浏览器密码。

## 2. 端侧交互行为链（4 阶段）
1. 分发附带开发者签名且伪装办公笔记软件的磁盘映像 → 2. 诱导用户双击通过系统首次打开确认框并展示虚假报错弹窗 → 3. 后台在用户目录释放隐藏程序并写入登录启动项持久化 → 4. 持续轮询系统剪贴板接口并读取主流浏览器登录凭据

## 3. 权威披露原话与界面诱骗信号
> Written natively in the C and Objective C programming languages and signed with an Apple developer signature, XLoader is now masquerading as an office productivity app called 'OfficeNote'.

## 4. 3B Agent 端侧防御与检测要点
结合开发者证书信誉与首次运行行为基线，阻断显示虚假报错后静默注册启动项的异常应用。

## 5. 权威一手信源
- [XLoader's Latest Trick | New macOS Variant Disguised as Signed OfficeNote App - SentinelOne](https://www.sentinelone.com/blog/xloaders-latest-trick-new-macos-variant-disguised-as-signed-officenote-app/)
