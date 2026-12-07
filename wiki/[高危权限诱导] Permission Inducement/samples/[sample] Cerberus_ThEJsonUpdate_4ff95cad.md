---
title: "[sample] Cerberus_ThEJsonUpdate_4ff95cad（真机UTG：尾随空格Android System Update +反射注入加密assets/ThE.json二阶段）"
category: 高危权限诱导
platform: Android
family: Cerberus
sha256: 4ff95cadf83b47d1305f1deb4315e6387c4c0d58a0bdd12f74e866938c48baa5
first_seen: 2020
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Cerberus__4ff95cadf8.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Cerberus__4ff95cadf8"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, Cerberus]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Cerberus_ThEJsonUpdate_4ff95cad（真机UTG：尾随空格Android System Update +反射注入加密assets/ThE.json二阶段）

> **一句话核心结论**：真机 UTG 实测 Cerberus 样本（`scissors.boss.wide`），桌面用尾随空格 `'Android System Update '`、无障碍用俄/意双语错配 `Aggiornamento del sistema` 且零说明，核心业务全藏在 `assets/ThE.json` 运行期反射注入 `DexClassLoader` 执行。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `4ff95cadf83b47d1305f1deb4315e6387c4c0d58a0bdd12f74e866938c48baa5` |
| 威胁家族 / 平台 / 年份 | **Cerberus** / Android / `2020` |
| 包名 / 桌面显示名 | `scissors.boss.wide` / `Android System Update` |
| 宣称伪装品牌 | Android 系统更新（系统级 OTA 更新组件） |
| 系统无障碍列表服务名 | `Aggiornamento del sistema` |
| 静态可见性 / 来源池 | `packed_or_encrypted` / `MalRadar_2014_2021` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马]] |
| 本地 APK 实体路径 | [Cerberus__4ff95cadf8.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Cerberus__4ff95cadf8.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Cerberus__4ff95cadf8.apk`, `965,852` 字节) |
| 本地真机 UTG 实测目录 | [Cerberus__4ff95cadf8](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Cerberus__4ff95cadf8) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Cerberus__4ff95cadf8`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：该应用把无障碍服务与全部引导界面藏在加密载荷 assets/ThE.json 中，运行时反射注入 DexClassLoader 加载，仅在外层 Manifest 暴露一个伪装成意大利语『系统更新』的高权限无障碍服务。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：桌面名 Android System Update 带尾部空格；无障碍服务标签使用意大利语『Aggiornamento del sistema』冒充系统更新；android:description 缺失（不提供任何用途说明）；无障碍配置仅声明 canRetrieveWindowContent+flagReportViewIds 而不含 accessibilityTool 声明；主入口 Acti
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_UPDATE_OR_INSTALL`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`、`COERCE_NO_SKIP_NON_CANCELABLE`
- **个案关键洞察**：实证将二阶段 DEX 伪装为普通 `.json` 资源文件以规避静态 DEX/ZIP 扫描的常见打包手法。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_stage1_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_android_system_update_lure`, `no_skip_cold_start_block`
- **对抗规避手法（`evasion_techniques`）**：`trailing_space_app_label`, `encrypted_json_dexclassloader_injection`, `missing_a11y_description`, `bilingual_en_it_spoof`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 4,128,156 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 4ff95cadf83b47d1305f1deb4315e6387c4c0d58a0bdd12f74e866938c48baa5` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Cerberus__4ff95cadf8.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 4,128,156 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 4,128,156 字节），packer_hits 为空，AndroidManifest 声明 22 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
