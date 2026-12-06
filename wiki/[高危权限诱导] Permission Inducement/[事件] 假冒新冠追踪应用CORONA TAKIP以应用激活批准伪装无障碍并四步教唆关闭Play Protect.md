---
title: "[事件] 假冒新冠追踪应用CORONA TAKIP以应用激活批准伪装无障碍并四步教唆关闭Play Protect"
category: 高危权限诱导
tags: [高危权限诱导, Banker, 土耳其疫情诱饵, 关闭PlayProtect, 远端WebView引导]
created: 2026-12-06
updated: 2026-12-06
---

# [事件] 假冒新冠追踪应用CORONA TAKIP以应用激活批准伪装无障碍并四步教唆关闭Play Protect

## 1. 事件与攻击范式概述
面向土耳其用户的疫情主题银行木马 `CORONA TAKIP` 将核心诱骗文案托管于远端 WebView，由无界面跳板 Activity 直接拉起系统无障碍设置页，诱使用户开启伪装成系统级审批项 `UYGULAMA AKTIFLESTIRME ONAYI`（应用激活批准）的服务，并专门设置 4 步向导 `ActivityPlayProtect` 教唆关闭 Google Play 保护机制。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Sova_NHS_COVID19_BlackScreen_UpdateAccess_A11y_2124777f|Android Sova 仿英国国家医疗服务 NHS COVID-19（黑屏调暗 + Update app accesses 无障碍诱导实样）]]（`2124777f7101`，`Android`，永久落盘验证）
- [[[sample] Banker_CoronaTakipPlayProtect_dfb54d6c]] — 真机 UTG 实测土耳其疫情主题木马 `CORONA TAKIP`，全部说辞托管于远端 WebView，由无界面 `ActivityAccessibility` 直跳系统无障碍页诱开伪称 `UYGULAMA AKTIFLESTIRME ONAYI`（应用激活批准）的服务，并内置专职 `ActivityPlayProtect` 分 4 步教唆关闭 Google Play 保护。
