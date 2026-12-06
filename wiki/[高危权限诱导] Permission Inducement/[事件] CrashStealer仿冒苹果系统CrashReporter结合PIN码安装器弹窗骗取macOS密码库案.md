---
title: "[事件] CrashStealer仿冒苹果系统CrashReporter结合PIN码安装器弹窗骗取macOS密码库案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-07"
hop: "Hop-96B"
ui_self_check: "Mac用户从第三方链接打开带PIN码校验的安装包，运行伪装苹果官方崩溃诊断图标与元数据的CrashReporter.app后立即弹出索要系统登录密码的认证框，输入后整机钥匙串与密码库瞬间被解锁盗走。"
---

# [事件] CrashStealer仿冒苹果系统CrashReporter结合PIN码安装器弹窗骗取macOS密码库案

## 0. §四.4 界面诱骗一句话自检
> Mac用户从第三方链接打开带PIN码校验的安装包，运行伪装苹果官方崩溃诊断图标与元数据的CrashReporter.app后立即弹出索要系统登录密码的认证框，输入后整机钥匙串与密码库瞬间被解锁盗走。

## 1. 事件摘要与核心载体
Malwarebytes于2026年7月披露自2026年5月起持续演进的macOS凭据窃密木马CrashStealer（检出名`MacOS.Stealer.Crash`）：攻击者为规避自动化沙箱动态扫描引入带PIN码门禁的安装流程，并将核心恶意程序伪装成macOS内置崩溃报告组件`CrashReporter.app`，盗用苹果正版工具图标与Bundle元数据降低用户警惕；受害者按页面给出的PIN码启动该应用瞬间，屏幕立即弹出伪造系统级身份验证对话框索取Mac账户开机密码，一旦输入即解锁系统Keychain密码保险库并注册名为`com.apple.crashreporter.helper`的LaunchAgent驻留后门。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼落地页提供带专属访问PIN码的安装器下载，诱导Mac用户手动输入PIN码绕过云沙箱静态与自动化分析 → 2. 释放冒用苹果原生图标、名称与元数据的`CrashReporter.app`营造系统官方诊断组件假象 → 3. 应用首次启动瞬间弹出伪造系统组件权限校验对话框，诱导用户输入本机登录密码 → 4. 捕获明文密码直接解锁提取macOS钥匙串及加密货币钱包数据，并写入`com.apple.crashreporter.helper`持久化守护项

## 3. 权威披露原话与界面诱骗信号
> Malwarebytes威胁情报指出，2026年活跃的CrashStealer结合PIN码门禁安装器与高度仿冒苹果原生组件的CrashReporter.app图标元数据欺骗用户，在启动瞬间弹出密码请求解锁Mac密码保险库并植入伪装apple命名的LaunchAgent。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR严禁位于非`/System/Library/CoreServices/`路径下的第三方Mach-O进程冒用`CrashReporter`名称与`com.apple.*`前缀注册LaunchAgent，并在未签名新装应用启动首秒即调起密码输入框时触发3B Agent强预警。

## 5. 权威一手信源
- [This Fake Apple App (CrashStealer) Can Unlock Your Mac's Password Vault - Malwarebytes](https://www.malwarebytes.com/blog/threat-intel/2026/07/this-fake-apple-app-can-unlock-your-macs-password-vault)
