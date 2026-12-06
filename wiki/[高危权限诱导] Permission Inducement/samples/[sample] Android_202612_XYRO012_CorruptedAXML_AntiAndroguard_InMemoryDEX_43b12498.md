---
title: "Android 2026-12 畸形 AXML 致盲静态解析器实样 XYRO-012.apk（Manifest 损坏致权限/包名解析归零却含内存 DEX 与改密原语）"
type: sample-analysis
track: "高危权限诱导"
platform: "Android"
family: "XYRO-CorruptedAXML-Dropper"
sha256: "43b124981f4d31dee1cec19b3f34d7a50a9edb1e8df4393db887e5fb826a2db8"
first_seen: "2026-12-01"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\43b124981f4d31de\43b124981f4d31dee1cec19b3f34d7a50a9edb1e8df4393db887e5fb826a2db8.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\43b124981f4d31dee1cec19b3f34d7a50a9edb1e8df4393db887e5fb826a2db8.zip"
parent_page: "[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md"
attack_surface: ["Android-Malformed-AXML-AntiAnalysis", "Android-InMemoryDex-Dropper", "Android-DeviceAdmin-PasswordReset"]
coercion_mechanisms: ["social-sideload-malformed-apk-delivery"]
evasion_techniques: ["corrupted-axml-manifest-blinding-androguard", "inmemory-dex-classloader-unpacking", "randomized-fake-fortune500-x509-cert"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Android 2026-12 畸形 AXML 致盲静态解析器实样 XYRO-012.apk（Manifest 损坏致权限/包名解析归零却含内存 DEX 与改密原语）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `43b124981f4d31dee1cec19b3f34d7a50a9edb1e8df4393db887e5fb826a2db8` |
| **归档 SHA-256（MalwareBazaar）** | `43b124981f4d31dee1cec19b3f34d7a50a9edb1e8df4393db887e5fb826a2db8` |
| **原始文件名 / 类型** | `XYRO-012.apk` / `apk`（`3,517,526` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Android` / `XYRO-CorruptedAXML-Dropper` |
| **首次捕获日期 / 情报标签** | `2026-12-01` / `apk, android` |
| **本地解包实样路径** | [43b124981f4d31dee1cec19b3f34d7a50a9edb1e8df4393db887e5fb826a2db8.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/43b124981f4d31de/43b124981f4d31dee1cec19b3f34d7a50a9edb1e8df4393db887e5fb826a2db8.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\43b124981f4d31de\43b124981f4d31dee1cec19b3f34d7a50a9edb1e8df4393db887e5fb826a2db8.apk`) |
| **本地原始加密归档路径** | [43b124981f4d31dee1cec19b3f34d7a50a9edb1e8df4393db887e5fb826a2db8.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/43b124981f4d31dee1cec19b3f34d7a50a9edb1e8df4393db887e5fb826a2db8.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\43b124981f4d31dee1cec19b3f34d7a50a9edb1e8df4393db887e5fb826a2db8.zip`) |
| **挂载父页面** | [[[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证]] |

## 2. 实样深度逆向摘要

2026-12-01 实时捕获的极具评审震撼力的 **对抗静态 Manifest 解析器致盲实样 `XYRO-012.apk`**（3.51 MB，同期见同构变种 `b12393d6` 与 `3392a090`）。样本故意构造畸形 `AndroidManifest.xml`（AXML）头部，致使主流开源静态分析器 **Androguard 解析出的包名、应用名、`targetSdk` 与权限列表全部归零（`pkg="", perm_count=0`）**，却依然可被 Android 系统宽容解析器安装运行！而直接扫描其 DEX 字节码与签名块则立即暴露 **`device_admin_reset_pwd`、`dynamic_dex_loader`、`inmemory_dex_loader`、`webview_js_interface`** 四大高危原语及伪造企业证书 **`OU=Whole Foods Market, O=Group O, C=SC`**！

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`(AXML损坏致Androguard解析为空)` / `(AXML损坏)`（`targetSdk=None`, `minSdk=None`）
- **权限与关键组件**：总计 **0 项权限**；`Accessibility=0`、`DeviceAdmin=0`、`NotificationListener=0`、`VpnService=0`、`HCE_NFC=0`、`Launchers=0`
- **DEX 高敏行为命中**：`device_admin_reset_pwd, dynamic_dex_loader, inmemory_dex_loader, webview_js_interface`
- **签名证书主体**：`Common Name: Lynde, Organizational Unit: Whole Foods Market, Organization: Group O, Locality: Ripatransone, State/Province: Delaware, Country: SC`（SHA-256: `D5 D8 00 FB B7 9E 09 06 DC A6 E5 07 83 33 54 90 63 95 F4 C8 71 6C 6E 41 93 DD 3A 6E CC B0 A5 CF`）
- 铁证传统 Manifest 规则失效：Androguard 静态提取 `pkg=""`, `perm_count=0`, `a11y=0`，但 DEX 字节码层实测命中 `device_admin_reset_pwd` + `inmemory_dex_loader` + `dynamic_dex_loader` + `webview_js_interface` 以及 `ip-api[.]com`/`instagram[.]com` 网络探针。
- 同系列随机名企证书生成器：2026-12-01 批量生成的 `Whole Foods Market / Group O`、`AMD / Gillette`、`NBC Universal` 均属同一地下打包流水线。

## 4. 真实诱导与攻击链还原

经即时通讯发送畸形 AXML 打包的 APK -> 导致仅依赖 Manifest 权限表或标准 AXML 解析的静态引擎漏判 -> 真机安装运行期通过 `InMemoryDexClassLoader` 释放并执行高危窃密/改密载荷。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：此样本强力向评审委员会证明 `SG` 架构必须实施 **“Manifest 畸形容错告警 + 独立 DEX 字节码直扫 + 证书异常校验”三路并行**：凡 ZIP 内存在 DEX 却出现 AXML 解析异常/权限归零的侧载 APK，直接判为高危对抗加壳样本！
