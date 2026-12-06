---
title: "[APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动"
category: APT攻击
tags: [APT攻击, Bahamut, Android间谍软件, SecureVPN, OpenVPN重打包, 无障碍窃密]
created: 2026-12-06
updated: 2026-12-06
---

# [APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动

## 1. 威胁背景与活动脉络
南亚雇佣兵式 APT 组织 **Bahamut** 长期通过伪造官网与社交私信定向投递木马化商业/开源 VPN 应用（如重打包 `OpenVPN` 与 `AnchorFree` SDK 的 `SecureVPN` 30+ MB 真实可用 VPN 客户端），借正常翻墙功能掩护在后台植入统一命名的 `com.example.monitoring.system.services.MasterAccessibilityService`，并配合国产/原生电池优化教学与 `FLAG_SECURE` 绕过持续窃取加密聊天、通话与锁屏凭据。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_Bahamut_OpenVPNKitKat_SessionA11y_767744f4|[sample] APT_Bahamut_OpenVPNKitKat_SessionA11y_767744f4（Bahamut APT 33.2MB OpenVPN二号变体SecureVPN：无障碍覆盖+PackageInstaller会话+AOSP密钥）]]（`sha256:767744f41c8f` · 本地实样已落盘）
- [[samples/[sample] APT_Bahamut_SecureVPN_FlagSecure_a7129007|[sample] APT_Bahamut_SecureVPN_FlagSecure_a7129007（Bahamut APT 30.4MB假SECURE VPN：AOSP测试密钥+无障碍+VPN+FLAG_SECURE探测+设置页文字引导）]]（`sha256:a71290070f82` · 本地实样已落盘）
- [[samples/[sample] APT_Bahamut_SecureVPN_OpenVPNRepack_1cf59c44|[sample] APT_Bahamut_SecureVPN_OpenVPNRepack_1cf59c44（Bahamut APT 33.2MB重打包OpenVPN实样SecureVPN：AOSP密钥+VpnService+无障碍覆盖+Session安装）]]（`sha256:1cf59c44c209` · 本地实样已落盘）
- [[[sample] APT_Bahamut_OpenVPN_b65a8edc]] — 33.2 MB 真实 Bahamut APT 安卓间谍样本（`com.openvpn.secure`，`SecureVPN`，SDK 31），完整保留真实 `OpenVPNService` 与 `libopenvpn.so`/`libovpn3.so` 原生库提供可用 VPN 掩护，暗中植入 `com.example.monitoring.system.services.MasterAccessibilityService` 与 8 项窃密 API。
- [[[sample] APT_Bahamut_AnchorFreeVPN_a40c7cab]] — 30.4 MB 另一支 Bahamut APT 变体（`com.secure.vpn`，`SECURE VPN`，SDK 29），改用 AnchorFree 商业 VPN SDK（`AFVpnService` + `libhydra.so`）作掩护，植入完全同名的 `MasterAccessibilityService`，并新增 `flag_secure_check`、`dynamic_dex_loader` 与手动关闭电池优化分步教学。
