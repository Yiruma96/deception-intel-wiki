---
title: "[sample] SpyNote_SystemInfoTranslucent_1495da4f（2026真机UTG：硬编码gp=11111零UI透明直跳+假系统包名systeminformation.android.app）"
category: 高危权限诱导
platform: Android
family: SpyNote
sha256: 1495da4ff455fceb8fc73f38b75d65be3435c649b2aaf014124e9c58da930c37
first_seen: 2026
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SpyNote__1495da4ff4.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\SpyNote__1495da4ff4"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, SpyNote]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] SpyNote_SystemInfoTranslucent_1495da4f（2026真机UTG：硬编码gp=11111零UI透明直跳+假系统包名systeminformation.android.app）

> **一句话核心结论**：2026 年真机 UTG 实测 SpyNote 样本（`cmf0.c3b5bm90zq.patch`，桌面俄语 `олях`），采用 `Theme.Translucent.NoTitleBar` 全透明无界面启动，凭开关位 `gp="11111"` 在冷启动与每次 `onResume` 静默直跳无障碍列表诱开伪系统包名 `systeminformation.android.app`，获权即自藏图标。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `1495da4ff455fceb8fc73f38b75d65be3435c649b2aaf014124e9c58da930c37` |
| 威胁家族 / 平台 / 年份 | **SpyNote** / Android / `2026` |
| 包名 / 桌面显示名 | `cmf0.c3b5bm90zq.patch` / `олях` |
| 宣称伪装品牌 | systeminformation.android.app（伪造的“系统信息”包名，用于冒充系统组件） |
| 系统无障碍列表服务名 | `systeminformation.android.app` |
| 静态可见性 / 来源池 | `clear` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |
| 本地 APK 实体路径 | [SpyNote__1495da4ff4.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__1495da4ff4.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyNote__1495da4ff4.apk`, `862,380` 字节) |
| 本地真机 UTG 实测目录 | [SpyNote__1495da4ff4](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/SpyNote__1495da4ff4) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\SpyNote__1495da4ff4`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：应用在完全无 UI、无任何说明文字的情况下，凭硬编码开关位 gp="11111" 于冷启动与每次 onResume 直接静默跳转系统无障碍设置页，服务名伪装为 systeminformation.android.app，获权后立即禁用自身桌面图标。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 android:label 使用 @string/s = "systeminformation.android.app" 而非真实应用名 олях；服务未配置 android:description（无任何授权说明）；应用主题为 Theme.Translucent.NoTitleBar 且启动 Activity 不加载任何布局，运行期无任何界面文字可被用户或 OCR 读取；启动器 
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`
- **个案关键洞察**：展示 2026 年极简“零 UI 透明跳转型”远控形态：不渲染任何可读诱骗卡片，纯靠 `HSDR` 捕获透明 Activity 循环强跳设置页 + `SG` 核验伪系统风格服务名即可高置信拦截。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | 辅助 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_full_device_rat`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`zero_ui_translucent_cold_start_and_onresume_loop`, `post_grant_self_hide_icon`
- **对抗规避手法（`evasion_techniques`）**：`spoofed_system_package_style_a11y_label`, `theme_translucent_no_titlebar_headless`, `missing_a11y_description`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 586,436 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 1495da4ff455fceb8fc73f38b75d65be3435c649b2aaf014124e9c58da930c37` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__1495da4ff4.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 586,436 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 586,436 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
