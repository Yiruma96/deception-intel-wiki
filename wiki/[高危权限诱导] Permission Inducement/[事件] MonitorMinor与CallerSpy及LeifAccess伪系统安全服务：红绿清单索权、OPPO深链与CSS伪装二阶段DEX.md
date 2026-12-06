---
title: "[事件] MonitorMinor与CallerSpy及LeifAccess伪系统安全服务：红绿清单索权、OPPO深链与CSS伪装二阶段DEX"
category: 高危权限诱导
tags: [高危权限诱导, MonitorMinor, CallerSpy, LeifAccess, 监控软件, OPPO深链, CSS伪装DEX]
created: 2026-12-06
updated: 2026-12-06
---

# [事件] MonitorMinor与CallerSpy及LeifAccess伪系统安全服务：红绿清单索权、OPPO深链与CSS伪装二阶段DEX

## 1. 事件与攻击范式概述
涵盖三类高隐蔽伪系统服务型 Android 监控与广告欺诈样本：`MonitorMinor` 以红绿权限清单强索 9 项高危权限并设“WiFi”隐藏别名；`CallerSpy` 冒充 `GSERVICES` 集成了针对 OPPO 悬浮窗的定向跳转；`LeifAccess` 则将二阶段 DEX 伪装为样式表 `assets/fields.css` 并经 Base64 + 16 轮循环 XOR 混淆驱动 `guide.gif` 逼权。

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] CallerSpy_GServicesOPPOLink_38acf261]] — Pool-02 实测 **CallerSpy** 间谍样本（`com.sas.gservices.accesibility`，`GSERVICES`），借大量假 Google Play Services 故障/更新弹窗冷启动批量索权，内置针对 OPPO 悬浮窗与应用详情页的定向跳转，同时在系统列表挂出零标签零说明的无障碍裸项。
- [[[sample] MonitorMinor_RedGreenChecklistWiFi_57881f38]] — 知名商业跟踪软件 **MonitorMinor** 实测样本（`Google Service`），先以红绿清单页一次性强索 9 项高危权限与悬浮窗，再在伪 `Settings` 页诱导开启描述仅为一词 `Receiver` 的无障碍服务，并暗置伪装为 `WiFi` 的隐藏入口别名。
- [[[sample] LeifAccess_FieldsCSS16XOR_6032c1a8]] — Pool-02 实测 **LeifAccess** 样本（`SystemSecurityServices`），全部敏感字符串经 Base64 + 16 轮循环 XOR 加密，更将二阶段恶意 DEX 伪装成前端样式文件 **`assets/fields.css`** 反射加载，前端以“防病毒”话术配 `guide.gif` 与 `Settings$Secure` 轮询逼开无障碍自动填表与点击。
