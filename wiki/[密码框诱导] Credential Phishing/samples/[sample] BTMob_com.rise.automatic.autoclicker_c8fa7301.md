---
title: "[sample] BTMob (com.rise.automatic.autoclicker.clicker / c8fa7301) 2026-12 Android 15科普特-西里尔混排同形字极简内存DEX投放器逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "BTMob"
platform: "Android"
sha256: "c8fa7301c5c440340f29041f3083b02c6a02a9585356d57505720eb8f9069a8e"
package: "com.rise.automatic.autoclicker.clicker"
parent_event: "../[事件] BTMobRat与Mamont与Coper实测Unicode品牌混淆样本.md"
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c8fa7301c5c44034\c8fa7301c5c440340f29041f3083b02c6a02a9585356d57505720eb8f9069a8e.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c8fa7301c5c440340f29041f3083b02c6a02a9585356d57505720eb8f9069a8e.zip"
sample_on_disk: true
attack_surface: ["android_package_install", "android_inmemory_dex_dropper", "android_credential_phishing"]
coercion_mechanisms: ["brand_impersonation_streaming_homoglyph", "stage1_minimal_perm_dropper"]
evasion_techniques: ["coptic_cyrillic_homoglyph_app_name", "inmemory_dex_classloader", "zero_a11y_manifest_footprint", "android15_target_sdk35"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# [sample] BTMob (`com.rise.automatic.autoclicker.clicker` / `c8fa7301`) 2026-12 Android 15 科普特-西里尔混排同形字极简内存 DEX 投放器逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **BTMob (2026-12-02 首发)** → [BTMobRat 等实测 Unicode 品牌混淆样本](../[事件]%20BTMobRat与Mamont与Coper实测Unicode品牌混淆样本.md) |
| 完整 SHA-256 | `c8fa7301c5c440340f29041f3083b02c6a02a9585356d57505720eb8f9069a8e` |
| 包名 / SDK / 大小 | `com.rise.automatic.autoclicker.clicker` / `minSdk=25 → targetSdk=35` (Android 15) / `17,076,556` 字节 |
| 应用名（同形字投毒） | **`сіⲛе тѵ`**（混合西里尔 `с`/`і`/`т` 与**科普特字母 `ⲛ` (U+2C9B) / `ѵ` (U+0475)**，肉眼仿冒流媒体品牌 `Cine TV`） |
| 签名证书 | AOSP 测试公开密钥：`CN=Android, OU=Android, O=Android, Email=android@android.com` |
| 特殊组件 / 权限面 | 零无障碍/零设备管理/零通知监听声明；仅 7 项权限（含 `REQUEST_INSTALL_PACKAGES`）＋ `InMemoryDexClassLoader` + `DexClassLoader` |
| 本地落盘样本路径 | [c8fa7301...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c8fa7301c5c44034/c8fa7301c5c440340f29041f3083b02c6a02a9585356d57505720eb8f9069a8e.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c8fa7301c5c44034\c8fa7301c5c440340f29041f3083b02c6a02a9585356d57505720eb8f9069a8e.apk`) |
| 本地加密归档包 | [c8fa7301...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c8fa7301c5c440340f29041f3083b02c6a02a9585356d57505720eb8f9069a8e.zip)（密码 `infected`） |

## 2. 2026 年底 Android 15 极简一阶段投放与跨脚本同形字对抗

1. **跨三大文字系统混排的科普特同形字**：样本于 **2026-12-02** 捕获，包名伪装成常见点击器 `com.rise.automatic.autoclicker.clicker`，但桌面显示名 `сіⲛе тѵ` 刻意混用西里尔字母与科普特字母，绕过常规拉丁/西里尔黑词库对流媒体盗版诱饵（`Cine TV`）的拦截。
2. **零无障碍 Manifest 静态隐身 + 内存加载 + 未知来源安装器**：为了规避 Android 15（`targetSdk=35`）对高危权限组合与受限设置的安装期拦截，外层 17 MB 壳完全不声明无障碍或悬浮窗，仅申请 `REQUEST_INSTALL_PACKAGES` 并在 DEX 中使用 `InMemoryDexClassLoader` 与 `DexClassLoader` 内存解密加载二阶段远控/窃密载荷（或引导安装完整版 BTMobRat 载荷如 `01dfc974`），形成典型“干净一阶段诱饵 + 未知来源二阶段接管”架构。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + 3B-Agent（可解决 ✅）**：SG 通过 **Unicode UTS #39 多脚本混排检测（科普特+西里尔）**、AOSP 公开测试签名、`InMemoryDexClassLoader` 与 `REQUEST_INSTALL_PACKAGES` 的高风险组合可在安装期标黑；HSDR 进一步盯防运行期未知来源 APK 安装诱导链。
