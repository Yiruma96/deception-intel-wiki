---
title: "[事件] 2026五步强制系统保护向导借假TalkBack无障碍列表与Android14受限设置高亮教学诱权案"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
tags: ["高危权限诱导", "无障碍服务", "五步向导", "Android14受限设置教学", "高仿TalkBack设置页", "伪造isAccessibilityTool", "劫持知名包名", "2026在野样本"]
family: "SegurancaProtecao_2026"
platform: "Android"
---

# [事件] 2026 五步强制“系统保护”向导借假 TalkBack 无障碍列表与 Android 14 受限设置高亮教学诱权案

## 1. 事件概要与 2026 工业化套路剖析
2026 年在野实测样本中出现一套高度工程化的葡语恶意框架 `com.seguranca.protecao.*`（含 `SetupWizardActivity`、`RestrictedSettingsActivity`、`GuidedOverlayService`、`UiAssistBridge`），攻击者将其批量重打包至知名合法工具包名（实测命中自动化工具 `com.arlosoft.macrodroid` 与 ES 文件管理器 `com.estrongs.android.pop`）下分发。

## 2. 四重叠加对抗机制
1. **伪造 `isAccessibilityTool="true"` + 企服化安全话术**：服务描述统一写为看似正规的 `"Serviço de otimização de renderização e acessibilidade de interface corporativa."`（企业界面渲染与无障碍优化服务），并直接开启 `canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=True`。
2. **显式 Android 14 受限设置三点菜单（⋮）分步教学**：内置专门的 `RestrictedSettingsActivity`，逐字指导受害者点击应用详情页右上角菜单（⋮）放开“允许受限设置”。
3. **高仿 TalkBack 系统无障碍设置列表 + 半透明指引叠层**：`GuidedOverlayService` 在系统设置顶部叠加半透明点击指引，并伪造包含 TalkBack 等条目的高仿无障碍列表与电池优化器向导，真机拒权后陷入无法退出的 `TRAPPED_ON_LURE_SCREEN` 滞留态。

### 实测在野样本逆向剖析（直接挂载）
- [SegurancaProtecao 2026 (`com.arlosoft.macrodroid` / `5be608a5`) — 劫持MacroDroid包名+五步向导+Android 14受限设置三点菜单教学与伪造isAccessibilityTool实测逆向](samples/[sample]%20SegurancaProtecao_macrodroid_5be608a5.md)
- [SegurancaProtecao 2026 (`com.estrongs.android.pop` / `9ed7b9dc`) — 劫持ES文件管理器包名+高仿TalkBack假无障碍列表与Android 14高亮深链实测逆向](samples/[sample]%20SegurancaProtecao_estrongs_9ed7b9dc.md)
