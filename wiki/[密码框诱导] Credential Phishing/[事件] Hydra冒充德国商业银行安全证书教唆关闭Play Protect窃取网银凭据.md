---
title: "[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据"
category: 密码框诱导
tags: [密码框诱导, Hydra, 德国商业银行, DexProtector, 关闭PlayProtect教唆]
created: 2026-12-06
updated: 2026-12-06
---

# [事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据

## 1. 事件与攻击范式概述
欧洲活跃的 Hydra 银行木马借 DexProtector 加壳，伪装成德国商业银行安全证书更新组件（`Commerzbank Sicherheitszertifikat`），以四步图文教学同时教唆受害者关闭 Google Play Protect 并开启无描述的 `InjAccessibilityService`，随即劫持网银凭据与交易验证码。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_202401_Hydra_CommerzbankSecurityCert_5Alias_DisablePlayProtect_789d04c9|Android 2024-01 Hydra 仿德国商业银行安全证书 Commerzbank Sicherheitszertifikat（5 图标别名 + 教唆关 Play Protect 实样）]]（`789d04c93488` · `Android` · 本地实样已落盘）
- [[samples/[sample] Android_Hydra_Chrome_5Alias_DualSigned_AMap_Overlay_9cf1ad53|Android Hydra 仿 Chrome 银行覆盖木马（AOSP+NP 双重签名 + 5 入口别名 + 混入合规定位 SDK 伪装实样）]]（`9cf1ad53db4a`，`Android`，永久落盘验证）
- [[samples/[sample] Android_Hydra_2024Feb_ChromeDualSignedAOSP_NP_bb5c7940|[sample] Android_Hydra_2024Feb_ChromeDualSignedAOSP_NP_bb5c7940（2024-02 Hydra银行木马仿Chrome：罕见泄露AOSP密钥+南京NP双证书签名+空名无障碍服务+悬浮窗与锁屏WebView窃密）]]（`sha256:bb5c79401899` · 本地实样已落盘）
- [[[sample] Hydra_CommerzbankCert_ceb48e4b]] — 2024 年真机 UTG 实测 Hydra 银行木马（`Commerzbank Sicherheitszertifikat`），DexProtector 加壳，以“安全更新+关闭 Google Play Protect/Scan device”恐吓四步教学配全屏悬浮指引诱开无名无描述的 `InjAccessibilityService`。
- [[[sample] Hydra_BAWAGSettingsAlias_f49e1713]] — 真机 UTG 实测 Hydra 样本，融 `BAWAG Security` / `GoogleReader` / 伪系统 **`Settings`** 图标别名三重伪装于一体，配套假 Play Protect 页面教唆关闭防护，并以分步教学诱开零描述裸开关 `InjAccessibilityService`。
- [[[sample] Hydra_CommerzbankUpdate4Step_5621f926]] — 真机 UTG 实测 Hydra 样本（`com.grand.yoypop`，`Commerzbank Update`），以多语种四步图文教学串联开启零描述 `InjAccessibilityService`、悬浮窗、忽略电池优化、默认短信与关闭 Play Protect 扫描，并预埋 `MainActivity2` 休眠别名。
- [[[sample] Hydra_CommerzbankPortalSettings_cd3ff09b]] — 真机 UTG 实测 Hydra 变体（`com.camp.make`，`Commerzbank Security`），身兼 `Commerzbank Security`/`Portal service`/`GoogleReader`/系统 `Settings` 齿轮图标别名四重身份，通过分步 `Step 1-4 + Go to settings` 教学配合悬浮遮罩诱导开启无描述全权无障碍服务。
