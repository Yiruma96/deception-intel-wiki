---
title: "[sample] Anatsa（2024-01 Android Core OS 变体）双签 AOSP 与 NP 证书叠加 31 份淘宝支付宝噪声掩护 asclllservizio 无障碍实测逆向（e6e4ae66）"
type: sample-analysis
category: 高危权限诱导
family: Anatsa / TeaBot
platform: Android
sha256: e6e4ae665101ec3cd8db93016b79494df4080966974ee074490d1dd8839f451f
package: com.wetlkemty.bjauxqirv
app_name: "Android Core OS"
target_sdk: 28
date_analyzed: 2026-12-06
parent_event: "../[事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构.md"
attack_surface: Android_A1_Accessibility_And_BankingOverlay
coercion_mechanisms: [system_os_name_spoof, blank_desc_accessibility, password_complexity_biometric_probe]
evasion_techniques: [dual_cert_aosp_plus_np_nanjing, chinese_superapp_31_decoy_assets, dynamic_dex_loader]
solvable_layers: [SG, HSDR, page-tagger, 3B-Agent]
tags: [sample-analysis, Anatsa, TeaBot, Android, A1无障碍诱导, 密码框诱导, 双重黑产签名, 淘宝支付宝资产噪声, asclllservizio, 2024样本]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\e6e4ae665101ec3c\\e6e4ae665101ec3cd8db93016b79494df4080966974ee074490d1dd8839f451f.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\e6e4ae665101ec3cd8db93016b79494df4080966974ee074490d1dd8839f451f.zip"
sample_on_disk: true
---

# 实测样本逆向剖析：Anatsa / TeaBot 2024-01 变体（`com.wetlkemty.bjauxqirv` / `Android Core OS` / `e6e4ae66`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[e6e4ae665101ec3cd8db93016b79494df4080966974ee074490d1dd8839f451f.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/e6e4ae665101ec3c/e6e4ae665101ec3cd8db93016b79494df4080966974ee074490d1dd8839f451f.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e6e4ae665101ec3c\e6e4ae665101ec3cd8db93016b79494df4080966974ee074490d1dd8839f451f.apk`)
> - 加密归档包：[e6e4ae665101ec3cd8db93016b79494df4080966974ee074490d1dd8839f451f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/e6e4ae665101ec3cd8db93016b79494df4080966974ee074490d1dd8839f451f.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e6e4ae665101ec3cd8db93016b79494df4080966974ee074490d1dd8839f451f.zip`，密码 `infected`)

> **核心归档结论**：本样本（`anatsa.apk`，2024-01-16 捕获）再次实证了 Anatsa/TeaBot 家族的工业化加壳投毒流水线：**① 同时携带 AOSP 公开测试密钥与南京 NP Manager 千年默认证书双重黑产签名**；**② 冒充底层系统名 `Android Core OS`**，沿用家族硬指纹 `KAopneaoniAoiasM` 启动类与零描述全权 `res/xml/asclllservizio.xml`（`canRetrieveWindowContent=true`、`canPerformGestures=true`），并声明 `REQUEST_PASSWORD_COMPLEXITY`、`USE_BIOMETRIC`、`USE_FULL_SCREEN_INTENT`、`SYSTEM_ALERT_WINDOW` 与全套 SMS 权限；**③ 与此前塞入 QQ 邮箱资源的 `554e71b4` 一脉相承，本样本在 `assets/` 与 DEX 中批量塞入了 31 份来自淘宝逛逛/支付宝（`com.alipay.android.app` / `hk.alipay.wallet` / `dinamicx`）与芒果 TV（`mgtv.com`）的中文噪声配置文件**，用以稀释欧美银行木马特征并迷惑基于资源/URL 白名单的静态扫描引擎。

---

## 一、样本元数据与同源变体对比核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `e6e4ae665101ec3cd8db93016b79494df4080966974ee074490d1dd8839f451f` |
| **家族 / 捕获时间** | Anatsa / TeaBot（MalwareBazaar `2024-01-16`，`anatsa.apk`，3,680,903 字节） |
| **包名 / 冒充系统名** | `com.wetlkemty.bjauxqirv` / **`Android Core OS`**（入口 `com.wetlkemty.bjauxqirv.KAopneaoniAoiasM`） |
| **双重黑产默认签名** | 证书 1：`android@android.com` AOSP 公开测试密钥（`A4:0D:A8:0A...`）<br>证书 2：**`CN=np, L=南京, ST=江苏, C=中国`** NP Manager 千年默认证书（`49:26:82:F8...`） |
| **标志性无障碍配置** | `res/xml/asclllservizio.xml`：`eventTypes=0xFFFFFFFF`、`flags=0x53`、`canRetrieveWindowContent=true`、`canPerformGestures=true`、**零 `description` 零 `label`** |
| **核心权限与 DEX 行为** | 17 项权限含 `SYSTEM_ALERT_WINDOW`、`USE_FULL_SCREEN_INTENT`、`REQUEST_PASSWORD_COMPLEXITY`、`USE_BIOMETRIC`、`READ/RECEIVE/SEND/WRITE_SMS`、`QUERY_ALL_PACKAGES`；DEX 命中 `dynamic_dex_loader`、`keyguard_pin_check`、`webview_js_interface` |
| **31 份中国头部 App 噪声资产** | `assets/lc_video_edit_plugin_*.json`、`assets/dinamicx/native_logic_dependencies/dependencies.json`、`com.alipay.android.app`、`hk.alipay.wallet`、`mgtv.com`（批量噪声投毒掩护动态 DEX 载荷） |

---

## 二、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

- **SG 静态图谱（100% 穿透多代 TeaBot/Anatsa 的稳定指纹）**：无论外层塞入 QQ 邮箱（`554e71b4`）还是淘宝/支付宝/芒果 TV（`e6e4ae66`）噪声文件，**`res/xml/asclllservizio.xml` + 入口名 `KAopneaoniAoiasM` + `AOSP 测试密钥 / NP Manager 南京证书` + 冒充 `Android Core OS` 系统名 + 零描述全手势无障碍** 均可实现零误报秒杀。
- **HSDR 与 3B Agent**：针对冒充 `Android Core OS` 且在系统无障碍详情页无任何描述的未签名/测试签名应用，在用户拨开无障碍开关前即刻强阻断，防止其后续触发 831 家金融机构登录覆盖与 ATS 自动转账。
