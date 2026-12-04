---
title: "[事件] Chameleon安卓银行木马中断生物识别迫使输入PIN码窃取解锁权"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-37A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "英国/意大利/全球"
date: "2024-01"
tactics: ["Credential Access", "Defense Evasion"]
tags:
  - "Hop-37A"
  - "RealWorldCase"
---

# [事件] Chameleon安卓银行木马中断生物识别迫使输入PIN码窃取解锁权

## 1. 事件摘要与核心载体
ThreatFabric 披露的新版 Chameleon 银行木马通过 Zombinder 伪装为 Chrome 侧载，新增 Android 13+ 受限设置图文引导教程及生物识别中断机制，在锁屏或敏感认证时强行阻断指纹/人脸解锁，逼迫用户改用 PIN 码并借无障碍键盘记录窃取后随时远程解锁盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼页面借 Zombinder 诱导侧载伪装为 Chrome 的 Chameleon 木马 → 2. 检测 Android 13+ 环境并弹出定制 HTML 图文指南诱导手动解除受限设置并开无障碍 → 3. 收到指令后反复中断指纹/人脸验证，迫使受害者改输 PIN 码并静默记录 → 4. 攻击者凭窃得的 PIN 码随时远程解锁设备并投放银行覆盖层窃资。

## 3. 权威披露原话与诱骗信号
> Upon meeting the specified conditions, the malware utilizes the AccessibilityEvent action to transition from biometric authentication to PIN authentication.

## 4. 3B Agent 端侧防御与检测要点
若手机突然频繁提示指纹/面容不可用且强制输入锁屏 PIN 码，应立即排查近期侧载应用与无障碍列表；端侧 Agent 监控无障碍进程干扰系统 Keyguard 认证弹窗的异常行为。

## 5. 权威一手信源
- [ThreatFabric: Chameleon Trojan Can Bypass Any Biometric Authentication](https://www.threatfabric.com/blogs/android-banking-trojan-chameleon-is-back-in-action)
