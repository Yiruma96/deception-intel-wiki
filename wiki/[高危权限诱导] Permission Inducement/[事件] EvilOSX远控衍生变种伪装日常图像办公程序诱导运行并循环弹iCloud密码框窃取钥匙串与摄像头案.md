---
title: "[事件] EvilOSX远控衍生变种伪装日常图像办公程序诱导运行并循环弹iCloud密码框窃取钥匙串与摄像头案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-09"
hop: "Hop-86B"
ui_self_check: "受害者双击伪装成日常工具或文档的应用后，桌面弹出高仿iCloud或系统偏好设置密码认证框，同时后台拉起Python脚本调用摄像头拍照与截取屏幕。"
---

# [事件] EvilOSX远控衍生变种伪装日常图像办公程序诱导运行并循环弹iCloud密码框窃取钥匙串与摄像头案

## 0. §四.4 界面诱骗一句话自检
> 受害者双击伪装成日常工具或文档的应用后，桌面弹出高仿iCloud或系统偏好设置密码认证框，同时后台拉起Python脚本调用摄像头拍照与截取屏幕。

## 1. 事件摘要与核心载体
Objective-See披露多起在野macOS攻击直接定制开源Python远控后门EvilOSX，将其封装伪装成图片查看或日常实用工具诱导用户双击运行；驻留com.apple随机命名LaunchAgent后，远程下发phish_credentials指令弹出高仿iCloud与系统认证密码框骗取明文开机密码解锁Keychain钥匙串，并调用内置模块抓拍摄像头画面、录制麦克风音频与截取桌面快照。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者将定制EvilOSX Python后门封装为伪装日常工具或文档图标的macOS程序诱导双击 → 2. 在用户LaunchAgents目录写入伪装com.apple前缀的plist启动项连接加密C2服务器 → 3. 接收指令调用原生弹窗组件展示高仿iCloud或系统重认证密码对话框骗取本机明文密码 → 4. 利用所获密码导出Chrome凭据与系统钥匙串并静默触发摄像头抓拍、麦克风录音及屏幕截图

## 3. 权威披露原话与界面诱骗信号
> Extracting the script reveals that it is the bot.py script from the EvilOSX backdoor, creating a user launch agent named com.apple.EOFHXpQvqhr.plist and supporting fake authentication prompts, webcam snapshots, screenshots, and Chrome password theft.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR拦截伪装com.apple命名空间的第三方用户级LaunchAgents脚本拉起密码提示弹窗、读取Chrome登录数据库及调用摄像头截屏的复合远控行为。

## 5. 权威一手信源
- [The Mac Malware of 2018: EvilOSX In-the-Wild Variants](https://objective-see.org/blog/blog_0x3C.html)
