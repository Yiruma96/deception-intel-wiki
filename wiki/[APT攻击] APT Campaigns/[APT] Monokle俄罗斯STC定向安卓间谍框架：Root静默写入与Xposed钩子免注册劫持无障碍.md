---
title: "[APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍"
category: APT攻击
tags: [APT攻击, Monokle, STC, Android间谍软件, Xposed钩子, 无界面静默无障碍]
created: 2026-12-06
updated: 2026-12-06
---

# [APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍

## 1. 威胁背景与技术突破
由俄罗斯 Special Technology Center (STC) 研发的 **Monokle** 移动间谍套件代表了国家级 APT 对 Android 无障碍监控面的极端绕过范式：既包括开机广播先尝试 Root 静默写库自授 `enabled_accessibility_services`，更演化出**完全不在 `AndroidManifest.xml` 注册无障碍服务、直接通过 Xposed 钩子伪造 `Settings.Secure` 返回值**静默键盘记录的无痕变种（重打包 Skype + 微软 MSA 登录 SDK）。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_Monokle_TrojanSignal79PermMicrosoftCert_61f9f376|[sample] APT_Monokle_TrojanSignal79PermMicrosoftCert_61f9f376（俄罗斯STC APT Monokle木马化Signal 79权限：伪Microsoft/Devoloper证书+AndroidSecurity连环静默拉三权）]]（`sha256:61f9f376728b` · 本地APK与审计目录已落盘）
- [[samples/[sample] APT_Monokle_TrojanBBMXposedZeroManifest_14aa69e6|[sample] APT_Monokle_TrojanBBMXposedZeroManifest_14aa69e6（俄罗斯STC APT Monokle木马化BBM：Manifest零无障碍声明+Xposed篡改Settings.Secure+HideApp隐身）]]（`sha256:14aa69e66133` · 本地APK与审计目录已落盘）
- [[samples/[sample] APT_Monokle_TrojanTelegramXposed_6eae6ac1|[sample] APT_Monokle_TrojanTelegramXposed_6eae6ac1（俄罗斯STC APT Monokle木马化Telegram UzbekChat：Manifest零无障碍注册+Xposed钩子篡改系统返回值自授全键盘记录）]]（`sha256:6eae6ac151c5` · 本地APK与审计目录已落盘）
- [[[sample] APT_Monokle_RootSilentA11y_ccc5736b]] — 俄罗斯 STC **Monokle APT** 实测样本（`Ultra GPS Logger`），将真实间谍逻辑加密于 XOR 二阶段 DEX，在开机/解锁广播后**优先尝试用 Root Shell 直接改写 `enabled_accessibility_services` 静默自授权**，仅在无 Root 时才零 UI 直跳系统设置页诱开冒名为 `AndroidSecurity` 的无描述全能服务。
- [[[sample] APT_Monokle_XposedHookNoManifest_024beb65]] — 评审委员会极高价值 APT 极端边界实样：重打包正版 `com.skype.raider`（携带真实微软 MSA 登录 SDK）的 **Monokle** 变种，**完全不在 `AndroidManifest.xml` 中注册无障碍服务**（系统无障碍列表彻底隐身），改由 Xposed 钩子伪造 `Settings.Secure` 返回值实现静默 `RecorderService` 键盘记录。
