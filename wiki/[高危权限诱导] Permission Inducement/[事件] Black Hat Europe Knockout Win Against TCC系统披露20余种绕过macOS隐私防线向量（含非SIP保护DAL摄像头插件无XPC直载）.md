---
title: "[事件] Black Hat Europe Knockout Win Against TCC系统披露20余种绕过macOS隐私防线向量（含非SIP保护DAL摄像头插件无XPC直载）"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-12"
hop: "Hop-126B"
ui_self_check: "攻击者在macOS上可绕过常规TCC隐私授权弹窗，例如向不受SIP保护的/Library/CoreMediaIO/Plug-Ins/DAL植入恶意插件，当系统应用开启视频流时该插件无XPC隔离直接载入宿主进程上下文窃取摄像头等TCC权限。"
---

# [事件] Black Hat Europe Knockout Win Against TCC系统披露20余种绕过macOS隐私防线向量（含非SIP保护DAL摄像头插件无XPC直载）

## 0. §四.4 界面诱骗一句话自检
> 攻击者在macOS上可绕过常规TCC隐私授权弹窗，例如向不受SIP保护的/Library/CoreMediaIO/Plug-Ins/DAL植入恶意插件，当系统应用开启视频流时该插件无XPC隔离直接载入宿主进程上下文窃取摄像头等TCC权限。

## 1. 事件摘要与核心载体
Black Hat Europe经典演讲《Knockout win against TCC, a.k.a. 20+ NEW ways to bypass your macOS privacy mechanisms》（Csaba Fitzl & Wojciech Reguła）系统披露逾20种绕过macOS TCC隐私保护的新型攻击向量，涵盖插件劫持、Launch Services、SQL追踪机制、iCloud、系统管理工具（Sysadmin tools）与Mount挂载点等七大类别；其中最具代表性的插件绕过路径指出：系统应用借Core Media I/O开启摄像头视频流时会自动加载位于/Library/CoreMediaIO/Plug-Ins/DAL的设备抽象层（DAL）插件，该目录不受SIP保护且与Core Media I/O之间缺乏XPC隔离层，恶意插件得以直接注入已获授权的宿主进程上下文零弹窗接管摄像头等TCC隐私资源。

## 2. 端侧交互行为链（4 阶段）
1. 恶意程序落地macOS终端后规避直接申请摄像头/麦克风/全盘访问TCC授权弹窗 → 2. 将特制恶意Bundle写入不受SIP保护的系统插件目录（如/Library/CoreMediaIO/Plug-Ins/DAL）或滥用Launch Services/Mount路径 → 3. 当用户打开合法会议或拍照应用调用Core Media I/O时，恶意插件无XPC隔离直接载入可信宿主进程上下文 → 4. 以宿主应用身份零新增弹窗窃取摄像头画面或其他受TCC保护的隐私数据

## 3. 权威披露核心信号与界面诱骗机制
> Black Hat Europe系统归纳20余种macOS TCC绕过手法，其中/Library/CoreMediaIO/Plug-Ins/DAL因非SIP保护且无XPC隔离可直接注入可信摄像头进程继承TCC权限。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需将/Library/CoreMediaIO/Plug-Ins/DAL等非SIP保护插件目录纳入重点完整性监控，拦截未签名或非预期第三方插件被会议/系统媒体进程加载。

## 5. 权威一手信源
- [Knockout win against TCC: 20+ NEW ways to bypass your macOS privacy mechanisms - Black Hat Europe](https://i.blackhat.com/EU-22/Thursday-Briefings/EU-22-Fitzl-Knockout-Win-Against-TCC.pdf)
