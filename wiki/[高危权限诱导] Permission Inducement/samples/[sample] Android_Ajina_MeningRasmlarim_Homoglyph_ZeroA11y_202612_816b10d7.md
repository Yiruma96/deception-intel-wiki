---
title: "Android 2026-12 Ajina 乌兹别克相册诱饵 mеning rаsmlаrim（西里尔同形字 + 13 权限零无障碍实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "Ajina"
sha256: 816b10d7a92f614960eb5d2a9ffd78c9a2343a4b5af6fc44b4e59fb585cc13c1
first_seen: "2026-12-06"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\816b10d7a92f6149\\816b10d7a92f614960eb5d2a9ffd78c9a2343a4b5af6fc44b4e59fb585cc13c1.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\816b10d7a92f614960eb5d2a9ffd78c9a2343a4b5af6fc44b4e59fb585cc13c1.zip"
attack_surface: ["Android-SMS-Stealer", "Android-MediaProjection"]
coercion_mechanisms: ["uzbek-photo-gallery-lure", "cyrillic-latin-homoglyph-name"]
evasion_techniques: ["cyrillic-homoglyph-label"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Android 2026-12 Ajina 乌兹别克相册诱饵 mеning rаsmlаrim（西里尔同形字 + 13 权限零无障碍实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `816b10d7a92f614960eb5d2a9ffd78c9a2343a4b5af6fc44b4e59fb585cc13c1` |
| **原始交付文件名 / 归档** | `Mening_Rasmlarim_AjinaBanker_816b10d7a92f.apk` |
| **归属家族 / 赛道** | `Ajina` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2026-12-06`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `2,656,019` 字节 |
| **本地落盘路径（永久留存）** | [816b10d7a92f614960eb5d2a9ffd78c9a2343a4b5af6fc44b4e59fb585cc13c1.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/816b10d7a92f6149/816b10d7a92f614960eb5d2a9ffd78c9a2343a4b5af6fc44b4e59fb585cc13c1.apk) |
| **本地归档路径** | [816b10d7a92f614960eb5d2a9ffd78c9a2343a4b5af6fc44b4e59fb585cc13c1.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/816b10d7a92f614960eb5d2a9ffd78c9a2343a4b5af6fc44b4e59fb585cc13c1.zip) |
| **父级事件档案** | [[[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据]] |

## 2. 核心发现摘要

2026-12-06 实时在野捕获的中亚银行/短信窃密家族 `Ajina` 实样（`pkg=kak.menya.zaebal`——俄语粗口开发包名；应用名 `mеning rаsmlаrim` 意为乌兹别克语“我的照片”，刻意混入西里尔与拉丁同形字）。样本仅声明 13 项权限、`targetSdk=33`、Manifest 零 `AccessibilityService` 声明，但经 MT Manager 混淆资源段仍保留 `Accessibility Service` 文案且 DEX 命中 `a11y_find_by_text` 与 `keyguard_pin_check`，由泄露 AOSP 测试钥签发。

## 3. 逆向与静态结构实证

- Unicode 同形字欺骗实证：应用名 `mеning rаsmlаrim` 经脚本检测同时混合 `CYRILLIC` 与 `LATIN` 字符集（`mixed_confusable_scripts=True`），规避基于纯拉丁词表的家族聚类。
- 精简权限 + 资源混淆：仅 13 项权限（`a11y=0`、`admin=0`、`vpn=0`），ARSC 资源采用 MT Manager 混淆键 `MT_Bin cp2lvJQE`（映射到 `Accessibility Service`），并内嵌动态加载 GIF `hxxps://i[.]gifer[.]com/OVTb[.]gif` 作为虚假加载遮罩。
- 泄露证书复用：由 `CN=Android, E=android@android.com, L=Mountain View` 泄露 AOSP 密钥签发，与同日 `MyGov.uz` 变种（`df42eaee`）共享完全相同的签名链与 MT Manager 打包流水线。

## 4. 完整诱导与攻击链还原

通过 Telegram/WhatsApp 群组投递“我的照片”诱导 APK -> 受害者侧载并授予短信/通讯录等 13 项权限 -> 播放外链加载动图掩护后台窃取短信验证码、检测锁屏状态并外传银行/钱包 OTP。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-SMS-Stealer`, `Android-Homoglyph-Social-Engineering`, `Android-Leaked-AOSP-Cert`
- **诱导心理机制**：`uzbek-private-photos-lure`, `cyrillic-latin-homoglyph-app-name`
- **对抗逃逸特征**：`mixed-cyrillic-latin-label`, `mt-manager-resource-obfuscation`, `zero-manifest-a11y-declaration`, `leaked-aosp-testkey`
- **分层落地判定**：`SG` 针对 `CN=Android` 泄露测试钥 + MT Manager `MT_Bin` 资源混淆 + 应用名西里尔/拉丁同形混排三联特征直接标黑；`HSDR` 在侧载应用后台静默读取短信并访问锁屏状态 API 时阻断；`page-tagger` 识别虚假相册加载弹窗；`3B-Agent` 结合粗口随机包名与相册诱饵语义冲突判定高危。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：未加壳单 DEX 且 13 项高危权限与 SMS/MediaProjection 字符串齐全，静态规则可稳定命中，无需越过静态边界。
- **落盘二进制精确校验**：`SHA-256 = 816b10d7a92f614960eb5d2a9ffd78c9a2343a4b5af6fc44b4e59fb585cc13c1` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/816b10d7a92f6149/816b10d7a92f614960eb5d2a9ffd78c9a2343a4b5af6fc44b4e59fb585cc13c1.apk)

**实证复核摘要**：单 DEX 未加壳 APK，凭 13 项高危权限（短信三件套、联系人、CALL_PHONE、DUMP）与 MediaProjection 字符串即可静态判定为无任何无障碍服务的短信/信息窃取投递器，按严苛口径改判 android_zero_a11y_dropper。静态边界：仅清单与字符串级证据，MD 所称 AOSP 测试签名未获实测支持。

**本地磁盘实测证据锚点**：
- SHA-256 实测与 MD 一致（816b10d7…13c1）；APK 692 条目、单 classes.dex 共 2,557,300 字节，packer_hits 为空，非壳非零 DEX。
- manifest 13 项权限含 READ_SMS/RECEIVE_SMS/SEND_SMS、READ_CONTACTS、CALL_PHONE、DUMP；dex 命中 AccessibilityNodeInfo 与 MediaProjection，但不含 AccessibilityService/BIND_ACCESSIBILITY_SERVICE。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称样本使用 leaked AOSP 测试签名，但 ground_truth 的 cert_files 为空，未见任何证书文件，签名声明缺乏实测佐证。
- MD 称 MT Manager 资源混淆，但 packer_hits 为空，混淆/加壳既未被证实也未被证伪。
<!-- CLAUDE_AUDIT_END -->
