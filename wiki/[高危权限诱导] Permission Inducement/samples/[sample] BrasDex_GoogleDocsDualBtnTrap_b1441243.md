---
title: "[sample] BrasDex_GoogleDocsDualBtnTrap_b1441243（真机UTG池02：假Google Docs双按钮陷阱——点Continuar与Cancelar均强跳无障碍设置）"
category: 密码框诱导
platform: Android
family: BrasDex
sha256: b14412435de7ebe13c434eef79a5c24dc2c48e5483d9db2aef30b569738f4b32
first_seen: 2023
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\BrasDex__b14412435d.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\BrasDex__b14412435d"
attack_surface: ["android_accessibility_abuse", "fake_document_lure"]
coercion_mechanisms: ["fake_cancel_button_settings_jump", "google_docs_brand_impersonation"]
evasion_techniques: ["boot_persistence", "battery_optimization_bypass"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 密码框诱导, BrasDex]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] BrasDex_GoogleDocsDualBtnTrap_b1441243（真机UTG池02：假Google Docs双按钮陷阱——点Continuar与Cancelar均强跳无障碍设置）

> **一句话核心结论**：巴西即时支付木马 **BrasDex** 极具欺骗性的交互陷阱样本（`com.mydocs.documents`，`Google Docs`）：弹窗表面提供“继续（Continuar）”与“取消（Cancelar）”两个按钮，逆向实证**两个按钮竟绑定同一个监听器，点取消同样强制跳转系统无障碍设置**诱开 `Ativar Google Docs`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `b14412435de7ebe13c434eef79a5c24dc2c48e5483d9db2aef30b569738f4b32` |
| 威胁家族 / 平台 / 年份 | **BrasDex** / Android / `2023` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.mydocs.documents` / `Google Docs` |
| 宣称伪装品牌 | Google Docs（Google 文档，冒充 Google 官方产品） |
| 系统无障碍列表服务名 | `Ativar Google Docs` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] ERMACV3与PixPirate银行覆盖层与即时支付劫持]] |
| 本地 APK 实体路径 | [BrasDex__b14412435d.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BrasDex__b14412435d.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BrasDex__b14412435d.apk`, `1,160,423` 字节) |
| 本地真机 UTG 实测目录 | [BrasDex__b14412435d](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/BrasDex__b14412435d) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\BrasDex__b14412435d`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：冷启动即弹单句葡语原生 AlertDialog，两个按钮（Continuar/Cancelar）共用同一监听强制跳转系统无障碍设置，且服务描述留空、桌面名伪装 Google Docs。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：包名 com.mydocs.documents 与 Google 无关；无障碍服务 android:description 完全留空（系统列表不显示用途）；引导 Activity activityToast 的 android:label="" 为空标签并叠加 Theme.Translucent.NoTitleBar 透明无标题主题；弹窗文案以 Base64 常量存储（co
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`COERCE_NO_SKIP_NON_CANCELABLE`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`
- **个案关键洞察**：“假取消按钮（Deceptive Cancel Trap）”直接击穿仅靠界面文本检查“是否存在取消按钮”的浅层合规规则，印证必须由 `SG` 字节码控制流分析 + `HSDR` 点击后跳转监控识别。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | **直接命中** |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_pix_payment_hijack`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_cancel_button_wired_to_settings_jump`, `fake_google_docs_lure`
- **对抗规避手法（`evasion_techniques`）**：`blank_label_translucent_toast_activity`, `missing_a11y_description`, `imperative_ativar_google_docs_a11y_label`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含假 Google Docs 双按钮无障碍诱导界面，属可被 SG 判定的诱骗 UI
- **落盘二进制精确校验**：`SHA-256 = b14412435de7ebe13c434eef79a5c24dc2c48e5483d9db2aef30b569738f4b32` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BrasDex__b14412435d.apk)

**实证复核摘要**：该 APK 为完整可解 DEX 的无障碍滥用样本，字节与清单实测确认其申请无障碍服务及开机、电池优化豁免等持久化权限；未见任何 UI 密码框或覆盖层，应从凭据钓鱼改判至无障碍权限诱导子轨。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、AccessibilityNodeInfo，同时申请 READ_CONTACTS、RECEIVE_BOOT_COMPLETED、REQUEST_IGNORE_BATTERY_OPTIMIZATIONS
- GT 中 URL 均为 hxxp://plus[.]google[.]com/ 与 hxxps://www[.]googleapis[.]com/ 授权端点，无恶意 C2 或银行覆盖层证据

**自查纠偏记录（较旧版报告修正项）**：
- 分类为 [密码框诱导]，但 GT 无任何覆盖层或密码输入证据（ui_pwd_hits 仅为 password/login/signin 等泛化串，可对应 Google OAuth 授权 URL），实际核心为无障碍权限诱导
<!-- CLAUDE_AUDIT_END -->
