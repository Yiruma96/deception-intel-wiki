---
title: "[sample] BasBanke_CleanDroid7Banks_facb9c5a（真机UTG：清理工具外壳按需触发+统一标签掩护七大巴西银行钓鱼覆盖页）"
category: 密码框诱导
platform: Android
family: basbanke
sha256: facb9c5af7061422e2edebcdf39384a6da7dc3d67a85052672982a7002b2c79a
first_seen: 2019
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] BasBanke伪装清理工具潜伏七大巴西银行覆盖界面与按需触发无障碍窃密.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\basbanke__facb9c5af7.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\basbanke__facb9c5af7"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 密码框诱导, basbanke]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: local_android_pool
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] BasBanke伪装清理工具潜伏七大巴西银行覆盖界面与按需触发无障碍窃密.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] BasBanke_CleanDroid7Banks_facb9c5a（真机UTG：清理工具外壳按需触发+统一标签掩护七大巴西银行钓鱼覆盖页）

> **一句话核心结论**：真机 UTG 实测巴西银行木马 BasBanke（`CleanDroid`），采用“点击首屏清理按钮才按需触发”规避冷启动沙箱，内置 7 家巴西银行原生钓鱼界面（`itaunormal`/`bradescoxim`/`santinha`/`brasilia1` 等）并将全部 Activity 标签伪装为 `CleanDroid`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `facb9c5af7061422e2edebcdf39384a6da7dc3d67a85052672982a7002b2c79a` |
| 威胁家族 / 平台 / 年份 | **basbanke** / Android / `2019` |
| 包名 / 桌面显示名 | `coyzin.lasterm.malanko` / `CleanDroid` |
| 宣称伪装品牌 | CleanDroid（清理/优化工具）+ 无障碍描述中的『Aplicativo oficial da rede（网络官方应用）』，实际内置 Itaú、Bradesco、Santander、Banco do Brasil、Caixa 等巴西银行仿冒页面 |
| 系统无障碍列表服务名 | `CleanDroid（服务未声明 android:label，系统无障碍列表回落显示应用名；说明文字为 descricao_brasil1 空泛文案）` |
| 静态可见性 / 来源池 | `partial_dynamic_or_remote` / `MalRadar_2014_2021` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] BasBanke伪装清理工具潜伏七大巴西银行覆盖界面与按需触发无障碍窃密]] |
| 本地 APK 实体路径 | [basbanke__facb9c5af7.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/basbanke__facb9c5af7.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\basbanke__facb9c5af7.apk`, `3,357,907` 字节) |
| 本地真机 UTG 实测目录 | [basbanke__facb9c5af7](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/basbanke__facb9c5af7) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\basbanke__facb9c5af7`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：伪装成清理工具 CleanDroid 的巴西银行木马，首屏按钮点击即弹出『设置>无障碍>服务名』的原生图文教学弹窗并强跳系统无障碍页，用户返回应用时反复重弹重跳形成拒权循环，获权后由无障碍服务执行反卸载/反撤权与银行仿冒页面覆盖。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：1) 全部 Activity 的 android:label 统一为 CleanDroid，掩盖 bb/itaunormal/bradescoxim/santinha/santa_empresarial/brasilia1/loginuniversalmaster 等银行页面语义；2) 主入口 android:excludeFromRecents=true 隐藏最近任务；3) 无障碍 andr
- **命中自动化行为模式标签**：`TRIG_FEATURE_ON_DEMAND`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_GIF_OR_IMAGE_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_UTILITY_CLEANER_DISGUISE`、`LURE_RESTRICTED_SETTINGS_COACHING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：重要边界案例：此类“按需触发（`TRIG_FEATURE_ON_DEMAND`）+ 清理工具伪装”样本不会在冷启动 0 秒就弹出无障碍页，必须依靠端侧实时交互期 `HSDR + 3B-Agent` 介入。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | **直接命中** |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_native_bank_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`feature_on_demand_trigger_not_cold_start`, `native_graphic_settings_coaching`, `refusal_relaunch_loop`
- **对抗规避手法（`evasion_techniques`）**：`unified_cleandroid_label_hiding_7_bank_activities`, `generic_official_network_a11y_description`, `anti_uninstall_a11y_block`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,305,884 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = facb9c5af7061422e2edebcdf39384a6da7dc3d67a85052672982a7002b2c79a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/basbanke__facb9c5af7.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,305,884 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,305,884 字节），packer_hits 为空，AndroidManifest 声明 34 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
