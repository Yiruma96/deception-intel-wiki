---
title: "[事件] DigitStealer与窃密家族定制磁盘映像箭头诱导将文件直接拖入终端窗口绕过公证拦截案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-11"
hop: "Hop-82B"
ui_self_check: "受害者在仿冒桌面工具的磁盘映像挂载界面中，被将安装文件拖入终端窗口即可完成安装的背景图示诱导，把伪装脚本直接拖进终端按回车执行，从而绕过Gatekeeper公证校验。"
---

# [事件] DigitStealer与窃密家族定制磁盘映像箭头诱导将文件直接拖入终端窗口绕过公证拦截案

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒桌面工具的磁盘映像挂载界面中，被将安装文件拖入终端窗口即可完成安装的背景图示诱导，把伪装脚本直接拖进终端按回车执行，从而绕过Gatekeeper公证校验。

## 1. 事件摘要与核心载体
DigitStealer等窃密战役弃用传统拖入应用程序文件夹的磁盘映像布局，改用内置终端替身图标与醒目箭头背景图，诱导用户将隐藏恶意脚本直接拖入终端窗口运行。

## 2. 端侧交互行为链（4 阶段）
1. 仿冒热门效率工具官网分发未签名磁盘映像 → 2. 挂载窗口通过定制箭头提示将安装图标拖入终端替身 → 3. 受害者拖拽执行脚本直接规避系统公证与隔离校验 → 4. 内存驻留窃密模块拉取远端载荷并回传隐私资产

## 3. 权威披露原话与界面诱骗信号
> Drag this to your Terminal to install

## 4. 3B Agent 端侧防御与检测要点
安全智能体需识别磁盘映像内嵌终端替身的异常布局，并对源自挂载卷且由终端交互式拉起的未签名脚本实施实时拦截。

## 5. 权威一手信源
- [DigitStealer: In-Depth Analysis of a New macOS Infostealer - Jamf Threat Labs](https://www.jamf.com/blog/jtl-digitstealer-macos-infostealer-analysis/)
- [Downloaded a Mac app? It could be an infostealer in disguise - Moonlock](https://moonlock.com/mac-apps-infostealer-in-disguise)
