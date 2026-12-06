---
title: "[APT] Dark Caracal组织OSX.CrossRAT钓鱼诱导Mac用户安装Java运行环境与伪装文档开启实时桌面流与键盘监听案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球政企与媒体"
date: "2018-01"
hop: "Hop-93B"
ui_self_check: "Mac用户受社交钓鱼消息诱导安装Java环境并双击打开伪装文档的JAR包后，用户目录悄然生成mediamgrs.plist开机启动项，后台拉起远程桌面截屏循环线程与jnativehook全局键盘鼠标监听器。"
---

# [APT] Dark Caracal组织OSX.CrossRAT钓鱼诱导Mac用户安装Java运行环境与伪装文档开启实时桌面流与键盘监听案

## 0. §四.4 界面诱骗一句话自检
> Mac用户受社交钓鱼消息诱导安装Java环境并双击打开伪装文档的JAR包后，用户目录悄然生成mediamgrs.plist开机启动项，后台拉起远程桌面截屏循环线程与jnativehook全局键盘鼠标监听器。

## 1. 事件摘要与核心载体
电子前哨基金会（EFF）、Lookout与Objective-See联合剖析Dark Caracal组织跨平台桌面间谍武器OSX.CrossRAT：攻击者通过社交媒体与鱼叉钓鱼诱导Mac目标（若本机未装Java则先社工引导安装Java运行环境）运行伪装文档的恶意JAR归档；程序识别macOS系统后将自身拷贝为~/Library/mediamgrs.jar并创建LaunchAgent开机自启，无需管理员root密码即可调用java.awt.Robot().createScreenCapture启动REMOTEDESKTOPTHREAD循环推流实时桌面画面，并加载jnativehook库开启全局键盘鼠标监听。

## 2. 端侧交互行为链（4 阶段）
1. 鱼叉钓鱼或社媒私信诱导macOS目标配置Java环境并双击执行伪装业务文档的JAR载荷 → 2. 自动识别macOS系统将自身复制至~/Library/mediamgrs.jar并写入LaunchAgents持久化 → 3. 接收远端指令拉起REMOTEDESKTOPTHREAD线程调用Java Robot接口高频抓拍串流桌面屏幕 → 4. 加载开源jnativehook原生钩子实时记录键盘敲击与鼠标动作并支持任意文件窃取与下发执行

## 3. 权威披露原话与界面诱骗信号
> Objective-See与Lookout联合分析指出，CrossRAT依靠社交钓鱼诱导Mac用户运行Java载荷写入mediamgrs.plist持久化，通过Java Robot接口循环截取并实时串流用户桌面屏幕，同时挂载jnativehook捕获全局按键。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR层严密监控/usr/bin/java进程向~/Library/LaunchAgents写入自启plist，并拦截Java虚拟机加载jnativehook捕获全局输入或高频触发CGWindowList/Robot屏幕抓图。

## 5. 权威一手信源
- [Analyzing CrossRAT: macOS Persistence, Screen Streaming & Keylogging in Dark Caracal - Jamf / Objective-See](https://www.jamf.com/blog/analyzing-crossrat/)
- [Check Point macOS Malware Encyclopedia: CrossRAT LaunchAgent and jnativehook Analysis](https://macos.checkpoint.com/families/CrossRAT/)
