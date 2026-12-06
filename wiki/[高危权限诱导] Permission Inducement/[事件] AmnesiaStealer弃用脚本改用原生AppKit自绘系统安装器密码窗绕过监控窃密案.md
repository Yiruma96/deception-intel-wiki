---
title: "[事件] AmnesiaStealer弃用脚本改用原生AppKit自绘系统安装器密码窗绕过监控窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-08"
hop: "Hop-82A"
ui_self_check: "受害者在程序坞呈现高仿系统设置系统图标的原生AppKit警告弹窗界面，被安装程序需要更改系统配置的话术欺骗，诱导输入本机开机密码并授予sudo提权及钥匙串解锁权限。"
---

# [事件] AmnesiaStealer弃用脚本改用原生AppKit自绘系统安装器密码窗绕过监控窃密案

## 0. §四.4 界面诱骗一句话自检
> 受害者在程序坞呈现高仿系统设置系统图标的原生AppKit警告弹窗界面，被安装程序需要更改系统配置的话术欺骗，诱导输入本机开机密码并授予sudo提权及钥匙串解锁权限。

## 1. 事件摘要与核心载体
AmnesiaStealer借仿冒下载页诱导终端执行加载命令，改用原生AppKit自绘安装器认证窗配合高仿系统设置图标骗密并克隆浏览器会话。

## 2. 端侧交互行为链（4 阶段）
1. 仿冒代码托管平台下载页诱导用户在终端粘贴执行加载命令 → 2. 主队列调用原生AppKit接口渲染高仿系统设置系统图标与安装器密码窗 → 3. 循环利用dscl校验用户输入密码并注入sudo与钥匙串解锁指令 → 4. 窃取钥匙串与备忘录数据并拉起无头浏览器实时劫持已登录会话

## 3. 权威披露原话与界面诱骗信号
> Installer wants to make changes. Enter your password to allow this.

## 4. 3B Agent 端侧防御与检测要点
基于端点安全框架监测临时目录自签名二进制直接调用原生界面认证弹窗及篡改安全存储密钥行为。

## 5. 权威一手信源
- [AmnesiaStealer: a multi-stage Rust-based macOS infostealer that hijacks Chromium browsers - Jamf Threat Labs](https://www.jamf.com/blog/amnesia-stealer-macos-infostealer-clickfix/)
- [New Mac malware AmnesiaStealer hijacks Chromium browsers - Moonlock](https://moonlock.com/amnesiastealer-hijacks-chromium-browsers)
