---
title: "[事件] Rafel RAT伪装社交与杀软界面诱授设备管理员并弹勒索锁屏"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-52A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球（美/中/印尼等）"
date: "2024-06"
ui_self_check: "受害者在仿冒Instagram、WhatsApp、电商平台或杀毒软件的界面中，被启用核心服务需加入省电白名单及授予管理权限的弹窗话术诱导，批准通知监听与设备管理员权限，最终遭遇密码篡改与全屏勒索锁屏。"
tags:
  - "Hop-52A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Rafel RAT伪装社交与杀软界面诱授设备管理员并弹勒索锁屏

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒Instagram、WhatsApp、电商平台或杀毒软件的界面中，被启用核心服务需加入省电白名单及授予管理权限的弹窗话术诱导，批准通知监听与设备管理员权限，最终遭遇密码篡改与全屏勒索锁屏。

## 1. 事件摘要与核心载体
Check Point 披露开源安卓远控 Rafel RAT 被用于全球约 120 起恶意活动：伪装 Instagram、WhatsApp、电商与杀毒应用界面，诱导授予通知监听、电池白名单与设备管理员权限，窃取 2FA 验证码并在用户试图卸载时重置锁屏密码弹出勒索界面。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼页投递伪装 Instagram/WhatsApp/杀软图标的 APK 诱导侧载 → 2. 启动弹出引导框诱导授予短信、通知监听、省电白名单与设备管理员权限 → 3. 常驻伪造系统通知栏静默外传通讯录与 2FA 验证码 → 4. 拦截撤销管理员操作重置锁屏密码、加密本地文件并弹出 Telegram 勒索窗口。

## 3. 权威披露原话与界面诱骗信号
> Under the guise of legitimate entities, the malware impersonates multiple widely recognized applications, including Instagram, WhatsApp, various e-commerce platforms, antivirus programs.

## 4. 3B Agent 端侧防御与检测要点
HSDR 校验主流社交/电商应用签名指纹并识别同时请求电池白名单、通知监听与 DeviceAdmin 的高危组合；3B Agent 拦截重置锁屏密码 API 调用。

## 5. 权威一手信源
- [Check Point Research: Rafel RAT Espionage to Ransomware](https://research.checkpoint.com/2024/rafel-rat-android-malware-from-espionage-to-ransomware-operations/)
