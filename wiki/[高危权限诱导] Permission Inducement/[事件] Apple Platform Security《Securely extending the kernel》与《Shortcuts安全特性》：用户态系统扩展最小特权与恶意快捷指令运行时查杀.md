---
title: "[事件] Apple Platform Security《Securely extending the kernel》与《Shortcuts安全特性》：用户态系统扩展最小特权与恶意快捷指令运行时查杀"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-12"
hop: "Hop-143B"
ui_self_check: "Apple官方系统扩展与快捷指令安全文档明确以用户态DriverKit/EndpointSecurity/NetworkExtension替代全权内核Kext，并对互联网下载的未审核Shortcuts快捷指令弹出强警告且接入云端更新的运行时恶意指令特征库。"
---

# [事件] Apple Platform Security《Securely extending the kernel》与《Shortcuts安全特性》：用户态系统扩展最小特权与恶意快捷指令运行时查杀

## 0. §四.4 界面诱骗一句话自检
> Apple官方系统扩展与快捷指令安全文档明确以用户态DriverKit/EndpointSecurity/NetworkExtension替代全权内核Kext，并对互联网下载的未审核Shortcuts快捷指令弹出强警告且接入云端更新的运行时恶意指令特征库。

## 1. 事件摘要与核心载体
综合Apple官方《Securely extending the kernel in macOS》与《Secure features in the Shortcuts app》：在系统扩展侧，macOS 10.15+以用户态运行的System Extensions（涵盖DriverKit、EndpointSecurity与NetworkExtension框架）取代拥有全系统内核特权的传统Kext，严格将权限收窄至声明功能范围并需用户显式审批；在自动化脚本侧，鉴于自定义Shortcuts快捷指令具备近似脚本与程序的强大能力且支持经iCloud跨设备分享，系统对来自互联网的快捷指令弹出“未经Apple审核”警告并允许用户预览内部动作，同时持续下载最新恶意软件定义在运行时阻断恶意快捷指令执行。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者为规避传统二进制可执行文件拦截，改以“一键领券/自动去水印/高速网络加速”名义向macOS用户投递恶意Shortcuts快捷指令链接，或伪装网络加速工具诱导批准NetworkExtension系统扩展 → 2. 用户打开外部快捷指令时，系统弹出未审核警示并提供动作审阅，同时依托动态下发的恶意定义执行运行时查杀 → 3. 黑产通过冗长无害动作包裹隐蔽Shell/URL上传动作企图麻痹用户审查，或借“驱动/代理组件必需”话术诱骗用户在系统设置批准恶意NetworkExtension → 4. 端侧防线需对包含Run Shell Script/外发文件动作的外部Shortcuts及低信誉NetworkExtension激活审批实施语义拦截

## 3. 权威披露核心信号与界面诱骗机制
> macOS以最小特权用户态System Extensions取代全权Kext，并对外部Shortcuts快捷指令实施未审核预览警示与动态恶意定义运行时查杀。

## 4. 3B Agent 端侧防御与检测要点
端侧SG与HSDR应审计含Run Shell Script、读取剪贴板/文件并外发网络请求的外部Shortcuts指令，并严审非知名VPN/安全厂商应用的NetworkExtension与EndpointSecurity系统扩展激活请求。

## 5. 权威一手信源
- [Securely extending the kernel in macOS - Apple Support](https://support.apple.com/guide/security-pdf/securely-extending-the-kernel-sec8e454101b/web)
- [Secure features in the Shortcuts app - Apple Support](https://support.apple.com/guide/security-pdf/secure-features-in-the-shortcuts-app-secec043bdae/web)
