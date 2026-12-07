---
title: "[sample] BTMob (com.rise.automatic.autoclicker.clicker / c8fa7301) 2026-12 Android 15科普特-西里尔混排同形字极简内存DEX投放器逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "BTMob"
platform: Android
sha256: c8fa7301c5c440340f29041f3083b02c6a02a9585356d57505720eb8f9069a8e
package: "com.rise.automatic.autoclicker.clicker"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c8fa7301c5c44034\\c8fa7301c5c440340f29041f3083b02c6a02a9585356d57505720eb8f9069a8e.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c8fa7301c5c440340f29041f3083b02c6a02a9585356d57505720eb8f9069a8e.zip"
sample_on_disk: true
attack_surface: ["android_inmemory_dex_dropper", "stage1_apk_installer"]
coercion_mechanisms: ["no_verified_coercion"]
evasion_techniques: ["minimal_stage1_dex", "payload_absent_static"]
solvable_layers: ["HSDR"]
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — GT 无任何 UI 诱骗文本或密码框证据，无 SG 可判定内容
- **落盘二进制精确校验**：`SHA-256 = c8fa7301c5c440340f29041f3083b02c6a02a9585356d57505720eb8f9069a8e` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c8fa7301c5c44034/c8fa7301c5c440340f29041f3083b02c6a02a9585356d57505720eb8f9069a8e.apk)

**实证复核摘要**：该样本为大体积外壳内仅含约 5 KB 极简 DEX 的第一阶段投递器，实测无无障碍服务声明、无 URL 与密码输入串；载荷未落盘，静态仅达元数据边界，应按零无障碍投递器改判子轨。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 仅命中 REQUEST_INSTALL_PACKAGES，不含 BIND_ACCESSIBILITY_SERVICE/AccessibilityService，符合零无障碍投递器特征
- total_dex_bytes=5,156、dex_count=1、so_files 为空、packer_hits 为空，且 urls 与 ui_pwd_hits 均为空

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称科普特-西里尔同形字品牌混淆与凭据钓鱼，但 GT 的 urls、ui_pwd_hits 均为空，包名为纯 ASCII 的 com.rise.automatic.autoclicker.clicker，同形字无法验证
- 17 MB APK 内 total_dex_bytes 仅 5,156 字节且无 .so，真实载荷不在包内，静态无法到达后续行为
<!-- CLAUDE_AUDIT_END -->
