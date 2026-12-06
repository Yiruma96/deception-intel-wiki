---
title: "[事件] 巴西WhatsApp定位诱饵WebView银行木马借冷启动葡语Toast直跳无障碍自授权窃密案"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
tags: ["密码框诱导", "高危权限诱导", "Banker", "WhatsApp定位诱饵", "无障碍自点击", "双包联动", "远端WebView覆盖", "在野样本"]
family: "Banker_WhatsLocal"
platform: "Android"
---

# [事件] 巴西 WhatsApp 定位诱饵 WebView 银行木马借冷启动葡语 Toast 直跳无障碍自授权窃密案

## 1. 事件概要
该巴西银行木马系列（包名特征 `service.webview.*`，核心代码空间 `desire.fenix.service.novoapp.packages.*`）利用用户好奇心理，以“免费实时追踪任意人的 WhatsApp 定位（`WLocalize - Ache Já!` / `WhatsLocal - Ache Já!`）”作为核心社工诱饵，将仅申请 `PACKAGE_USAGE_STATS` 与 `SYSTEM_ALERT_WINDOW` 的极简权限外壳与远端 WebView（`bitsolution[.]info`）银行覆盖层结合。

## 2. 诱骗与自授权对抗链
应用冷启动即跳过任何说明界面，直接以葡语 Toast 催促开启无障碍并强跳 `ACCESSIBILITY_SETTINGS`，拒绝则由 `MainService.a11yperms` 持续重跳；服务详情页利用 `<br>` 换行排版的“完全免费、实时定位”营销话术弱化系统警告；获权后通过 `A11y.getNodeInfoes` 自动点击系统确认与悬浮窗开关，并连发 `BACK` 键压制系统覆盖警告与卸载页，同时联动拉起兄弟二阶段包。

### 实测在野样本逆向剖析（直接挂载）
- [Banker (`service.webview.strongwebview` / `4a021903`) — 假WhatsApp实时定位器冷启动Toast直跳无障碍+自点允许与双包联动实测逆向](samples/[sample]%20Banker_WLocalize_strongwebview_4a021903.md)
- [Banker (`service.webview.kiszweb` / `bf531cb8`) — 兄弟变体WhatsLocal冷启动Toast跳无障碍+ToastWindow自索悬浮窗加载远端钓鱼实测逆向](samples/[sample]%20Banker_WhatsLocal_kiszweb_bf531cb8.md)
