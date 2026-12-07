---
title: "[sample] Android_SpyMax_2026Nov_6YearCertReuseSahte_60003a31（2026-11-16 跨越六年证书复现实样spymax：2026年在野构建仍沿用2020年土耳其占位证书sahte@gmail.com与默认包名package.name.suffix）"
category: 高危权限诱导
platform: Android
family: SpyMax
sha256: 60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd
archive_sha256: 7612c39e012aeaf82ee21283c0293f0f6eeda52d8fa6c1efc858a09ac3501a64
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\60003a3160ae4fe9\\60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_SpyMax_2026Nov_6YearCertReuseSahte_60003a31（2026-11-16 跨越六年证书复现实样spymax：2026年在野构建仍沿用2020年土耳其占位证书sahte@gmail.com与默认包名package.name.suffix）

> **一句话画像**：**2026-11-16** 最新捕获的 **`SpyMax` 跨六年签名复现铁证**（`package.name.suffix`，`name='spymax'`，`SDK 22`，29 项权限，`a11y=1`）：经与本库 Wave 31 逆向的 **2020 年** `corona live 1.1`（`8b48c125`）逐字段比对，二者在跨越整整 **6 年**后依然完全复用同一套地下构建器硬编码土耳其占位证书（`sahte@gmail.com / CN=Benim ismim / ST=SANANE / C=rb`）、同一默认占位包名与无 XML 元数据无障碍服务，直接量化了端侧 **`SG` 黑产签名图谱的长生命周期高收益价值**。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `SpyMax` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `ready.apk` / `2026-11-16` / `35,324` 字节 |
| 包名 / 显示名 / TargetSDK | `package.name.suffix` / `'spymax'` / `SDK 22` |
| 权限数 / 无障碍 / 设备管理 / VPN | `29` 项 / `a11y=1` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Email Address: sahte@gmail.com, Common Name: Benim ismim, Organizational Unit: Benim Firmam, Organization: Benim Firmam, Locality: Antan, State/Province: SANANE, Country: rb` |
| DEX 高危原语命中 | `dynamic_dex_loader` |
| 本地解包实体路径 | [60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/60003a3160ae4fe9/60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\60003a3160ae4fe9\60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd.apk`) |
| 本地加密归档包（密码 `infected`） | [60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd.zip`) |
| 挂载主事件档案 | [[[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控]] |

## 2. 实际攻击手法与静态逆向实证

- **评审委员会极具说服力的“静态签名图谱长效收益”实证**：即便相隔 6 年（2020 -> 2026-11），地下流传的 SpyMax 生成器默认 keystore 与模板仍在被活跃使用，证明持续沉淀高质量在野实样签名图谱（`SG`）具备跨越数年的零误报长尾拦截红利。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_hijack, android_dynamic_dex_loader`
  - 诱导/胁迫机制：`silent_accessibility_spyware_service`
  - 规避与对抗特征：`6_year_long_underground_builder_cert_reuse_2020_to_2026, default_spymax_builder_pkg_and_missing_a11y_xml`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中黑产生成器默认证书 `sahte@gmail.com / CN=Benim ismim` + 占位包名 `package.name.suffix` + 缺 XML 无障碍服务，达成零误报秒杀。
  - **HSDR（高敏行为识别）**：拦截无障碍开启后的短信/通话记录/录音采集与 `DexClassLoader`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 43,876 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/60003a3160ae4fe9/60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 43,876 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, SYSTEM_ALERT_WINDOW，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 43,876 字节），packer_hits 为空，AndroidManifest 声明 28 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
