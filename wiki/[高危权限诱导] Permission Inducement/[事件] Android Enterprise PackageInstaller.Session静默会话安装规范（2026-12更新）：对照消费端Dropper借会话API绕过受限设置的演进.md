---
title: "[事件] Android Enterprise PackageInstaller.Session静默会话安装规范（2026-12更新）：对照消费端Dropper借会话API绕过受限设置的演进"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-145A"
ui_self_check: "2026年12月更新的Android Enterprise专用设备宝典详述PackageInstaller.Session会话式APK安装流程（企业完全受管DPC可无交互commit），对照出消费端Dropper木马同样借PackageInstaller会话安装规避Android 13+受限设置拦截的演进路线。"
---

# [事件] Android Enterprise PackageInstaller.Session静默会话安装规范（2026-12更新）：对照消费端Dropper借会话API绕过受限设置的演进

## 0. §四.4 界面诱骗一句话自检
> 2026年12月更新的Android Enterprise专用设备宝典详述PackageInstaller.Session会话式APK安装流程（企业完全受管DPC可无交互commit），对照出消费端Dropper木马同样借PackageInstaller会话安装规避Android 13+受限设置拦截的演进路线。

## 1. 事件摘要与核心载体
Android Enterprise官方《专用设备实战宝典（Dedicated Devices Cookbook）》（2026年12月1日更新）展示了基于PackageInstaller.Session（createSession→openWrite写入APK流→commit）的标准会话式安装实现：在企业完全受管设备的DPC管理员权限下，session.commit()可直接完成无用户交互静默安装。在消费端攻防对抗中，由于Android 13+对直接从浏览器/文件管理器点击安装的侧载APK强制施加“受限设置（Restricted Settings）”封锁无障碍与通知监听权限，现代Dropper木马（如SecuriDropper、Zombinder等）正是刻意仿效商店客户端采用PackageInstaller.Session会话式API分发二阶段银行木马，以此绕过受限设置并诱导用户单次确认即可释放完整高危权限。

## 2. 端侧交互行为链（4 阶段）
1. 传统直接下载并点击安装的银行木马APK在Android 13+上触发“受限设置”封锁，导致受害者无法直接开启无障碍开关 → 2. 攻击者将投毒架构拆分为轻量级Dropper外壳与内嵌Payload，先诱导受害者为Dropper授予REQUEST_INSTALL_PACKAGES未知来源安装权限 → 3. Dropper随即调用PackageInstaller.createSession()/openWrite()/commit()以会话式安装器身份释放二阶段银行木马，借部分系统对会话安装来源的判定差异绕过受限设置 → 4. 端侧SG与HSDR需重点审计非官方应用商店APK调用PackageInstaller.Session写入内嵌raw/assets APK流的行为

## 3. 权威披露核心信号与界面诱骗机制
> Android PackageInstaller.Session原生服务于应用商店与受管DPC会话式安装，却被消费端Dropper木马广泛滥用于绕过Android 13+受限设置。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应在静态检测中将非应用商店且申请REQUEST_INSTALL_PACKAGES、调用PackageInstaller.createSession并内嵌加密APK资产的应用直接判定为高危Dropper。

## 5. 权威一手信源
- [专用设备实战宝典 | Android Enterprise](https://developer.android.com/work/dpc/dedicated-devices/cookbook?hl=zh-cn)
