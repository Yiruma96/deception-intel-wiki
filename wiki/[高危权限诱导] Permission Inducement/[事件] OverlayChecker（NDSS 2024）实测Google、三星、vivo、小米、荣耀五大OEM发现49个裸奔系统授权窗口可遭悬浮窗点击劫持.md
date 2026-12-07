---
title: "[事件] OverlayChecker（NDSS 2024）实测Google、三星、vivo、小米、荣耀五大OEM发现49个裸奔系统授权窗口可遭悬浮窗点击劫持"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-02"
hop: "Hop-124A"
ui_self_check: "跨五大商用Android OEM实测发现49个未启用SYSTEM_FLAG_HIDE_NON_SYSTEM_OVERLAY_WINDOWS防覆盖标志的高敏系统授权窗（涵盖默认支付、证书安装、USB与蓝牙配对、卸载确认），恶意应用借悬浮窗诱点即可静默穿透。"
---

# [事件] OverlayChecker（NDSS 2024）实测Google、三星、vivo、小米、荣耀五大OEM发现49个裸奔系统授权窗口可遭悬浮窗点击劫持

## 0. §四.4 界面诱骗一句话自检
> 跨五大商用Android OEM实测发现49个未启用SYSTEM_FLAG_HIDE_NON_SYSTEM_OVERLAY_WINDOWS防覆盖标志的高敏系统授权窗（涵盖默认支付、证书安装、USB与蓝牙配对、卸载确认），恶意应用借悬浮窗诱点即可静默穿透。

## 1. 事件摘要与核心载体
香港理工大学、香港大学与清华大学联合团队在NDSS 2024发布OverlayChecker自动化检测研究，对Google、Samsung、Vivo、Xiaomi与Honor五大厂商共8套商用Android系统开展系统级排查，共发现49个缺失防非系统悬浮窗覆盖标志（SYSTEM_FLAG_HIDE_NON_SYSTEM_OVERLAY_WINDOWS）的高敏系统应用窗口（包括默认支付切换PaymentDefaultDialog、根证书安装CertInstaller、USB权限UsbPermissionActivity、蓝牙权限BluetoothPermissionActivity及卸载确认UninstallerActivity等）；报告提交后已有15处获厂商确认并分配5个CVE（其中3个为高危），直指Google既有防覆盖开发指南表述模糊导致OEM大面积漏防。

## 2. 端侧交互行为链（4 阶段）
1. 恶意应用以常规浮窗工具形态诱导用户在商用Android设备上授予SYSTEM_ALERT_WINDOW悬浮窗权限 → 2. 针对五大OEM系统中未加防覆盖标志的49类高敏授权窗（如CertInstaller/PaymentDefaultDialog/BluetoothPermissionActivity）发起Intent拉起 → 3. 在系统真实确认按钮上方无缝铺设表面无害的诱饵悬浮窗按钮 → 4. 用户点击表层控件即穿透批准安装受信任证书、更改默认支付应用或批准USB/蓝牙授权

## 3. 权威披露核心信号与界面诱骗机制
> OverlayChecker在Google、三星、vivo、小米、荣耀五家厂商8套商用系统中检出49个裸奔高敏系统授权窗（含CertInstaller与PaymentDefaultDialog），15处获确认并分配5个CVE。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应在系统窗口管理层为证书安装、默认支付、USB/蓝牙配对与卸载确认等全量安全敏感Activity强制补齐SYSTEM_FLAG_HIDE_NON_SYSTEM_OVERLAY_WINDOWS，彻底封堵悬浮窗穿透点击劫持。

## 5. 权威一手信源
- [Beyond the Surface: Uncovering the Unprotected Components of Android Against Overlay Attack (Slides) - NDSS 2024](https://www.ndss-symposium.org/wp-content/uploads/2024-35-slides.pdf)
