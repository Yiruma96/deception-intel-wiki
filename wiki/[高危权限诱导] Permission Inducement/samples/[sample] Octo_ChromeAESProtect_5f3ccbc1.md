---
title: "[sample] Octo_ChromeAESProtect_5f3ccbc1（真机UTG：假Chrome壳+AES加密二阶段DEX+保护设备泛化话术+空白标签Activity）"
category: 高危权限诱导
platform: Android
family: Octo
sha256: 5f3ccbc143370c214b2afcbbb3d54a0f9cdc8e9e09f266800700ea0532353957
first_seen: 2023
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Octo__5f3ccbc143.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Octo__5f3ccbc143"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, Octo]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Octo_ChromeAESProtect_5f3ccbc1（真机UTG：假Chrome壳+AES加密二阶段DEX+保护设备泛化话术+空白标签Activity）

> **一句话核心结论**：真机 UTG 实测 Octo 样本（`com.earlysince27`），桌面与无障碍同名伪装 `Chrome` 并以“保护设备”泛化话术申请全屏读窗与控件 ID 权限，含空白标签 Activity（`p040j`）及 AES 加密二阶段 DEX 隐藏真实控屏流程。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `5f3ccbc143370c214b2afcbbb3d54a0f9cdc8e9e09f266800700ea0532353957` |
| 威胁家族 / 平台 / 年份 | **Octo** / Android / `2023` |
| 包名 / 桌面显示名 | `com.earlysince27` / `Chrome` |
| 宣称伪装品牌 | Chrome（Google 浏览器品牌）+ 设备安全防护工具双重伪装 |
| 系统无障碍列表服务名 | `Chrome` |
| 静态可见性 / 来源池 | `packed_or_encrypted` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏]] |
| 本地 APK 实体路径 | [Octo__5f3ccbc143.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Octo__5f3ccbc143.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Octo__5f3ccbc143.apk`, `2,381,042` 字节) |
| 本地真机 UTG 实测目录 | [Octo__5f3ccbc143](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Octo__5f3ccbc143) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Octo__5f3ccbc143`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以伪装成 Chrome 的壳应用承载 AES 加密二阶段 DEX，无障碍服务在系统列表中自称“保护设备”却申请读取全屏内容与控件 ID 的最高权限，真正诱导流程藏在加密载荷内。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：应用 label 与无障碍服务 label 均指向 @string/a=Chrome；Activity com.earlysince27.p040j 的 android:label 为空串；类名/包名整体混淆为 siAq、QBMyedEjW、com.earlysince27.p085d 等无意义串；加密资产文件名使用 MD5 十六进制（src/AF5EE28C7D99D788F1E2B8A0F
- **命中自动化行为模式标签**：`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：延续 Octo 家族高标准化打包器特征，进一步充实 Chrome 冒名集群的实证样本量。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_stage1_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_chrome_impersonation`, `generic_protect_device_a11y_lure`
- **对抗规避手法（`evasion_techniques`）**：`aes_encrypted_stage2_dex`, `empty_label_activity`, `randomized_component_names`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 4,834,232 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 5f3ccbc143370c214b2afcbbb3d54a0f9cdc8e9e09f266800700ea0532353957` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Octo__5f3ccbc143.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 4,834,232 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 4,834,232 字节），packer_hits 为空，AndroidManifest 声明 34 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_SMS, RECEIVE_SMS, SEND_SMS, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
