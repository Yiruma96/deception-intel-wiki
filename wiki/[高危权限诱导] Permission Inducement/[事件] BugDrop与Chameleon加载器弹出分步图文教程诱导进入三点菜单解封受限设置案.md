---
title: "[事件] BugDrop与Chameleon加载器弹出分步图文教程诱导进入三点菜单解封受限设置案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲与北美"
date: "2023-12"
hop: "Hop-81B"
ui_self_check: "受害者在恶意应用弹出的本地分步指引页面诱骗下，进入系统应用信息页点击右上角三点菜单手动开启允许受限设置开关，并进一步授予无障碍控制权限。"
---

# [事件] BugDrop与Chameleon加载器弹出分步图文教程诱导进入三点菜单解封受限设置案

## 0. §四.4 界面诱骗一句话自检
> 受害者在恶意应用弹出的本地分步指引页面诱骗下，进入系统应用信息页点击右上角三点菜单手动开启允许受限设置开关，并进一步授予无障碍控制权限。

## 1. 事件摘要与核心载体
ThreatFabric披露BugDrop及后续加载器伪装实用工具，检测到系统受限设置拦截后弹出动态分步图文指引，诱导用户进入三点菜单解封受限设置并开启无障碍。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过钓鱼落地页诱骗受害者侧载伪装实用工具的加载器与Chameleon银行木马安装包 → 2. 木马探测到目标设备启用安卓受限设置防护导致无障碍开关呈灰色不可点状态 → 3. 应用立即加载内置分步图文网页引导受害者前往系统应用信息页右上角三点菜单点选允许受限设置 → 4. 解封限制后诱导受害者返回无障碍菜单开启辅助控制权限从而窃取网银凭据

## 3. 权威披露原话与界面诱骗信号
> Upon receiving confirmation of Android 13 Restricted Settings being present on the infected device, the banking trojan initiates the loading of an HTML page. The page is guiding users through a manual step-by-step process to enable the Accessibility Service on Android 13 and higher.

## 4. 3B Agent 端侧防御与检测要点
检测本地网页或浮窗中包含三点菜单与允许受限设置字样的分步图文指引，对侧载应用解封高危权限实施强阻断。

## 5. 权威一手信源
- [BugDrop: the first malware trying to circumvent Google's security Controls - Threat Fabric](https://www.threatfabric.com/blogs/bugdrop-new-dropper-bypassing-google-security-measures)
- [Android Banking Trojan Chameleon can now bypass any Biometric Authentication - Threat Fabric](https://www.threatfabric.com/blogs/android-banking-trojan-chameleon-is-back-in-action)
