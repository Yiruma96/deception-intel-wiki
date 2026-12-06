---
title: "Android 2026-12 WWVPN 二阶段隐身主体（30 权限无障碍+通知+VPN + 零图标 + 仿开源 AmneziaVPN 实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Android"
family: "WWVPN-SpyRAT-Stage2"
sha256: "99800101105de2f9620f7370df1c58556bef707f0a24bcb2aa08290daef4a62f"
first_seen: "2026-12-06"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\99800101105de2f9\99800101105de2f9620f7370df1c58556bef707f0a24bcb2aa08290daef4a62f.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\99800101105de2f9620f7370df1c58556bef707f0a24bcb2aa08290daef4a62f.zip"
parent_page: "[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md"
attack_surface: ["Android-Accessibility-Abuse", "Android-Notification-Listener", "Android-VpnService-MITM", "Android-CallScreening-Abuse"]
coercion_mechanisms: ["forced-enable-google-play-services-lure", "open-source-amneziavpn-decoy-cover", "hidden-zero-launcher-persistence"]
evasion_techniques: ["zero-launcher-activity-hiding", "obfuscated-r-prefix-arsc-keys", "post-session-dropper-restricted-bypass"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Android 2026-12 WWVPN 二阶段隐身主体（30 权限无障碍+通知+VPN + 零图标 + 仿开源 AmneziaVPN 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `99800101105de2f9620f7370df1c58556bef707f0a24bcb2aa08290daef4a62f` |
| **归档 SHA-256（MalwareBazaar）** | `99800101105de2f9620f7370df1c58556bef707f0a24bcb2aa08290daef4a62f` |
| **原始文件名 / 类型** | `wwvpn_stage4_svm1_core_99800101105d.apk` / `apk`（`1,087,587` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Android` / `WWVPN-SpyRAT-Stage2` |
| **首次捕获日期 / 情报标签** | `2026-12-06` / `apk, BadPack, banker, ShadowSVM1` |
| **本地解包实样路径** | [99800101105de2f9620f7370df1c58556bef707f0a24bcb2aa08290daef4a62f.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/99800101105de2f9/99800101105de2f9620f7370df1c58556bef707f0a24bcb2aa08290daef4a62f.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\99800101105de2f9\99800101105de2f9620f7370df1c58556bef707f0a24bcb2aa08290daef4a62f.apk`) |
| **本地原始加密归档路径** | [99800101105de2f9620f7370df1c58556bef707f0a24bcb2aa08290daef4a62f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/99800101105de2f9620f7370df1c58556bef707f0a24bcb2aa08290daef4a62f.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\99800101105de2f9620f7370df1c58556bef707f0a24bcb2aa08290daef4a62f.zip`) |
| **挂载父页面** | [[[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证]] |

## 2. 实样深度逆向摘要

2026-12-06 与一阶段 `4bd98941` 配对的 **`WWVPN` 二阶段隐身主体**（`wwvpn_stage4_svm1_core`，`pkg=com.irondev.lite`，`targetSdk=34`，30 项权限，`a11y=1 + notif=1 + vpn=1`，`launchers=0`）。样本内混入知名开源反审查工具 **`hxxps://amnezia[.]org`** 引用做合法 VPN 伪装，同时保留 `%1$s won't work unless you enable Google Play services` 强迫启用话术、`Screening an incoming call` 来电拦截与 6 项核心 DEX 劫持原语（含 `keyguard_pin_check` 与 `webview_js_interface`）。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`com.irondev.lite` / `WWVPN`（`targetSdk=34`, `minSdk=26`）
- **权限与关键组件**：总计 **30 项权限**；`Accessibility=1`、`DeviceAdmin=0`、`NotificationListener=1`、`VpnService=1`、`HCE_NFC=0`、`Launchers=0`
- **DEX 高敏行为命中**：`a11y_global_action, a11y_window_content, keyguard_pin_check, package_installer_session, vpn_service_prepare, webview_js_interface`
- **提取外联/特征 URL（已去活）**：`hxxps://amnezia[.]org, hxxps://plus[.]google[.]com/`
- 完整两阶段对照样本：与 `4bd98941` 构成 `WWVPN` 完整投放—驻留闭环，进一步交叉验证 `BestVPN`/`WWVPN`/`GolosRu` 共享同一俄系 `r_<12字符>` 混淆母体。
- 开源 VPN 品牌寄生伪装：DEX 含 `hxxps://amnezia[.]org` 字符串，利用俄语区对开源翻墙工具的高信任度降低受害者与分析师戒心。

## 4. 真实诱导与攻击链还原

由 `4bd98941` 经 Session 安装落地 -> 零桌面图标隐藏 -> 借强制启用 Google Play 服务弹窗攫取无障碍、通知监听、VPN 与来电筛选 -> 窃取锁屏 PIN、OTP 与银行凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `launchers=0` + `a11y+notif+vpn` + `r_<12字符>` 模板实现家族级静态通杀；`HSDR` 与 `page-tagger` 在强迫开启无障碍界面实时阻断。
