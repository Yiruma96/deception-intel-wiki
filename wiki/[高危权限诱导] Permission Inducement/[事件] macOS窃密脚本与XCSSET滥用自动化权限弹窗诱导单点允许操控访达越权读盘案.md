---
title: "[事件] macOS窃密脚本与XCSSET滥用自动化权限弹窗诱导单点允许操控访达越权读盘案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-03"
hop: "Hop-82A"
ui_self_check: "受害者在系统弹出的AppleEvents自动化控制权限确认对话框界面，被应用程序正常协同需控制访达或系统事件的表象麻痹，无需密码直接点击好按钮授予跨进程控制权限。"
---

# [事件] macOS窃密脚本与XCSSET滥用自动化权限弹窗诱导单点允许操控访达越权读盘案

## 0. §四.4 界面诱骗一句话自检
> 受害者在系统弹出的AppleEvents自动化控制权限确认对话框界面，被应用程序正常协同需控制访达或系统事件的表象麻痹，无需密码直接点击好按钮授予跨进程控制权限。

## 1. 事件摘要与核心载体
XCSSET与Atomic变种发送跨进程指令触发免密码自动化TCC弹窗，诱导用户单点允许控制访达，借访达隐式完全磁盘访问权复制敏感文件。

## 2. 端侧交互行为链（4 阶段）
1. 恶意加载器或编译态脚本在后台先关闭系统输出音量掩盖文件复制提示音 → 2. 向访达或系统事件发送跨进程指令触发自动化控制权限确认弹窗 → 3. 利用免管理员密码的低门槛交互诱导用户点击好按钮完成永久授权 → 4. 借用访达不可撤销的完全磁盘访问特权静默复制受保护文稿与钥匙串

## 3. 权威披露原话与界面诱骗信号
> Granting FDA in the usual way requires an administrator password. However, one can grant consent for automation of the Finder (and thus backdoor FDA) without a password. A consent dialog with a simple click-through will suffice

## 4. 3B Agent 端侧防御与检测要点
通过端点安全TCC事件流严控向访达发送文件复制指令的自动化授权请求，阻断借访达代理读取敏感目录。

## 5. 权威一手信源
- [Bypassing macOS TCC User Privacy Protections By Accident and Design - SentinelLabs](https://www.sentinelone.com/labs/bypassing-macos-tcc-user-privacy-protections-by-accident-and-design/)
- [TCCing is Believing: Apple finally adds TCC events to Endpoint Security! - Objective-See](https://objective-see.org/blog/blog_0x7F.html)
