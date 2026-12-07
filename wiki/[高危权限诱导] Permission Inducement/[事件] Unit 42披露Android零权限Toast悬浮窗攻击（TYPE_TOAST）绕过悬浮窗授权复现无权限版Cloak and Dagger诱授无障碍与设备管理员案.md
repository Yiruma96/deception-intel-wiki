---
title: "[事件] Unit 42披露Android零权限Toast悬浮窗攻击（TYPE_TOAST）绕过悬浮窗授权复现无权限版Cloak and Dagger诱授无障碍与设备管理员案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2017-09"
hop: "Hop-126A"
ui_self_check: "在未升级Android 8.0的设备上，恶意侧载应用无需申请SYSTEM_ALERT_WINDOW悬浮窗权限且无需经Google Play安装，即可直接滥用TYPE_TOAST提示窗覆盖系统设置界面诱骗用户开启无障碍服务与设备管理员权限。"
---

# [事件] Unit 42披露Android零权限Toast悬浮窗攻击（TYPE_TOAST）绕过悬浮窗授权复现无权限版Cloak and Dagger诱授无障碍与设备管理员案

## 0. §四.4 界面诱骗一句话自检
> 在未升级Android 8.0的设备上，恶意侧载应用无需申请SYSTEM_ALERT_WINDOW悬浮窗权限且无需经Google Play安装，即可直接滥用TYPE_TOAST提示窗覆盖系统设置界面诱骗用户开启无障碍服务与设备管理员权限。

## 1. 事件摘要与核心载体
Palo Alto Networks Unit 42于2017年9月披露零权限Android覆盖层高危漏洞（Android Toast Overlay Attack，影响Android 8.0之前全线版本，于2017年9月安全公告修复）：受IEEE S&P《Cloak and Dagger》启发，研究发现传统叠加层攻击必须先获SYSTEM_ALERT_WINDOW悬浮窗权限，而攻击者可直接滥用无需任何特殊权限声明、亦不受应用商店来源限制的“Toast类型（TYPE_TOAST）”窗口绘制任意大小的全屏交互遮罩覆盖于其他应用与系统设置页之上，从而以零前置权限诱骗受害者开启Android无障碍服务与授予设备管理员权限，进而实施凭据窃取、静默装包与锁屏勒索。

## 2. 端侧交互行为链（4 阶段）
1. 恶意应用在AndroidManifest中不声明高危悬浮窗权限，借常规渠道落地Android < 8.0终端 → 2. 利用TYPE_TOAST窗口类型在零特殊权限前提下绘制高仿诱饵全屏覆盖窗 → 3. 将诱饵Toast窗口精准叠加于系统无障碍服务或设备管理员激活按钮上方诱骗用户误点 → 4. 骗取无障碍与设备管理员特权后转入凭据窃取、静默安装与勒索锁机

## 3. 权威披露核心信号与界面诱骗机制
> Unit 42揭示滥用TYPE_TOAST窗口可完全摆脱SYSTEM_ALERT_WINDOW前置权限依赖，实现零权限版Cloak and Dagger诱授无障碍与设备管理员。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR在旧版及定制OEM Android系统中需严格限制TYPE_TOAST窗口尺寸、驻留时长与触控透传属性，严禁Toast类窗口覆盖任何系统授权与设置界面。

## 5. 权威一手信源
- [Android Toast Overlay Attack: “Cloak and Dagger” with No Permissions - Unit 42](https://unit42.paloaltonetworks.com/unit42-android-toast-overlay-attack-cloak-and-dagger-with-no-permissions/)
