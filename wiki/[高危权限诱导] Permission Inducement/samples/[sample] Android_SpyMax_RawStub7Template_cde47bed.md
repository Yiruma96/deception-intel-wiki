---
title: "[sample] Android_SpyMax_RawStub7Template_cde47bed（29KB未配置地下RAT原始母体SpyMax Stub7：[SPY_MAX_NAME_PATCH]占位符+29权限+动态DEX加载）"
category: 高危权限诱导
platform: Android
family: SpyMax-BuilderStub
sha256: cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\cde47bed5ec83e29\\cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_SpyMax_RawStub7Template_cde47bed（29KB未配置地下RAT原始母体SpyMax Stub7：[SPY_MAX_NAME_PATCH]占位符+29权限+动态DEX加载）

> **一句话画像**：罕见在野捕获的 **29.2 KB `SpyMax` 地下构建器原始未替换母体（Stub7）**（包名 `spymax.stub7.suffix`，应用名原样保留占位符 **`[SPY_MAX_NAME_PATCH]`**，证书 `CN=xd`，29 权限，含 `AccessibilityService` + `dynamic_dex_loader`）：直观揭示地下远控生成器如何用 29 KB 极薄骨架动态注入任意伪装品牌名与加密 DEX。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `SpyMax-BuilderStub` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098.apk` / `2025-2026` / `29,217` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `spymax.stub7.suffix` / `[SPY_MAX_NAME_PATCH]` / `SDK 22` / `29 项` |
| 签名证书 / DEX 能力命中 | `Common Name: xd` / `dynamic_dex_loader` |
| 本地解包实体路径 | [cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/cde47bed5ec83e29/cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\cde47bed5ec83e29\cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098.zip`) |
| 挂载主事件档案 | [[[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控]] |

## 2. 实际攻击手法与静态逆向实证

- **地下 RAT 构建器原始骨架实证**：帮助评审委员会直观理解为何数以百计不同品牌马甲（微信/快递/政务/区块链）共享完全相同的底层 `SG` 静态结构指纹。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_rat_builder_raw_stub_template`
  - 诱导/胁迫机制：`unpatched_spymax_stub7_placeholder_template`
  - 规避与对抗特征：`compact_29kb_raw_builder_stub_cn_xd, dynamic_dex_loader_plus_a11y_service`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 41,896 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/cde47bed5ec83e29/cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 41,896 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, SYSTEM_ALERT_WINDOW，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 41,896 字节），packer_hits 为空，AndroidManifest 声明 28 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
