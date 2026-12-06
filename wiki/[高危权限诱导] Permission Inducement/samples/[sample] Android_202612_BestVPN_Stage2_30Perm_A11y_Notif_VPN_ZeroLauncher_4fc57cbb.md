---
title: "Android 2026-12 BestVPN 二阶段隐身主体（30 权限无障碍+通知+VPN+来电筛选 + 零桌面图标实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "Android"
family: "BestVPN-SpyRAT-Stage2"
sha256: "4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4"
first_seen: "2026-12-06"
source_pool: "live_malwarebazaar"
parent_event: "[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4fc57cbb6911f63c\4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4.zip"
attack_surface: ["Android-Accessibility-Abuse", "Android-Notification-Listener", "Android-VpnService-MITM", "Android-CallScreening-Abuse"]
coercion_mechanisms: ["forced-enable-service-blocking-lure", "hidden-zero-launcher-persistence"]
evasion_techniques: ["zero-launcher-activity-hiding", "obfuscated-r-prefix-arsc-keys", "post-session-dropper-restricted-bypass"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# Android 2026-12 BestVPN 二阶段隐身主体（30 权限无障碍+通知+VPN+来电筛选 + 零桌面图标实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4` |
| **原始交付文件名 / 归档** | `bestvpn_stage4_svm1_core_4fc57cbb6911.apk` |
| **归属家族 / 赛道** | `BestVPN-SpyRAT-Stage2` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2026-12-06`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,069,014` 字节 |
| **本地落盘路径（永久留存）** | [4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/4fc57cbb6911f63c/4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4.apk) |
| **本地归档路径** | [4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/4fc57cbb6911f63cbaac72624078e10fa7f6c940485f3bcb92aad289a1798ab4.zip) |
| **父级事件档案** | [[[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证]] |

## 2. 核心发现摘要

2026-12-06 与一阶段投放器 `a2ca87cf` 同日捕获的 **`BestVPN` 二阶段隐身主体**（`pkg=com.edgelogic.reader`，`targetSdk=34`，30 项权限，`a11y=1 + notif=1 + vpn=1`，`launchers=0`）。经由一阶段 `Session` 释放后绕过 Android 受限设置，ARSC 混淆键 `r_tnozyuarzstz` 直接暴露强迫文案 **`%1$s won't work unless you enable ...`** 及来电筛选键 `Screening an incoming call`，DEX 命中 `a11y_global_action`、`a11y_window_content`、`keyguard_pin_check`、`vpn_service_prepare` 与 `webview_js_interface`。

## 3. 逆向与静态结构实证

- 强迫开启权限话术与来电拦截：ARSC 直接保留 `%1$s won't work unless you enable ...` 与 `Screening an incoming call`，诱使用户交出无障碍、通知、VPN 与来电筛选全套控制权。
- 同家族多马甲批量生产：同日 `WWVPN`（`99800101` / `4bd98941`）复刻了完全相同的一/二阶段配对与 `r_<12字符>` 混淆骨架，证实该俄语系 VPN 投放产线正在工业化运转。

## 4. 完整诱导与攻击链还原

由一阶段 `a2ca87cf` 经 `PackageInstaller$Session` 释放落地 -> 无桌面图标隐藏自身 -> 借“不开启权限应用无法工作”话术逼授无障碍、来电筛选、通知监听与 VPN -> 接管短信/通知 OTP、拦截银行风控来电并执行网银 WebView 覆盖。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Accessibility-Abuse`, `Android-Notification-Listener`, `Android-VpnService-MITM`, `Android-CallScreening-Abuse`
- **诱导心理机制**：`forced-enable-service-blocking-lure`, `hidden-zero-launcher-persistence`
- **对抗逃逸特征**：`zero-launcher-activity-hiding`, `obfuscated-r-prefix-arsc-keys`, `post-session-dropper-restricted-bypass`
- **分层落地判定**：`SG` 针对 `launchers=0` + `a11y+notif+vpn` 三组件 + `r_<12字符>` ARSC 混淆直接判黑；`HSDR` 在由非官方商店 Session 安装的新应用立即请求无障碍与来电筛选时强制拦截；`page-tagger` 识别强迫授权弹窗。
