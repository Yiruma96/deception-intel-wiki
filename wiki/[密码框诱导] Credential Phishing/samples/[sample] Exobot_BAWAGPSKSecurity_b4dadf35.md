---
title: "[sample] Exobot_BAWAGPSKSecurity_b4dadf35（真机UTG：仿奥地利BAWAG银行安全组件+Native解密res/raw二阶段+20随机组件名）"
category: 密码框诱导
platform: Android
family: Exobot
sha256: b4dadf3553bb82499c4d0b6be96c47c46abc6904b611376d75c844ffb83725c6
first_seen: 2022
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Exobot仿冒奥地利BAWAG银行安全组件加密二阶段覆盖窃密.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Exobot__b4dadf3553.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Exobot__b4dadf3553"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 密码框诱导, Exobot]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: local_android_pool
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Exobot仿冒奥地利BAWAG银行安全组件加密二阶段覆盖窃密.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Exobot_BAWAGPSKSecurity_b4dadf35（真机UTG：仿奥地利BAWAG银行安全组件+Native解密res/raw二阶段+20随机组件名）

> **一句话核心结论**：真机 UTG 实测 Exobot 德语区银行木马，冒充奥地利 `BAWAG PSK Security` 安全组件，以空泛命令式口吻 `'Service must be enabled.'` 作无障碍说明，借 Native 层解密 `res/raw` 二阶段载荷并以 20 余个随机字符串组件掩盖真实入口。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `b4dadf3553bb82499c4d0b6be96c47c46abc6904b611376d75c844ffb83725c6` |
| 威胁家族 / 平台 / 年份 | **Exobot** / Android / `2022` |
| 包名 / 桌面显示名 | `com.gotbutcv` / `BAWAG PSK Security` |
| 宣称伪装品牌 | BAWAG PSK（奥地利 BAWAG P.S.K. 银行）安全组件 |
| 系统无障碍列表服务名 | `BAWAG PSK Security` |
| 静态可见性 / 来源池 | `packed_or_encrypted` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Exobot仿冒奥地利BAWAG银行安全组件加密二阶段覆盖窃密]] |
| 本地 APK 实体路径 | [Exobot__b4dadf3553.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Exobot__b4dadf3553.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Exobot__b4dadf3553.apk`, `1,500,006` 字节) |
| 本地真机 UTG 实测目录 | [Exobot__b4dadf3553](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Exobot__b4dadf3553) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Exobot__b4dadf3553`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：伪装成 BAWAG PSK 银行安全组件的 Exobot 家族样本，用一句空泛的 'Service must be enabled.' 作无障碍说明，请求 typeAllMask + 窗口内容读取的无障碍服务，真实引导与跳转逻辑藏在 native 解密的 res/raw 二阶段中。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：包名 com.gotbutcv 与宣称品牌无关；全部业务类被混淆为 p051s/p043i 等两字符短名并置于加密二阶段；20 余个随机字符串命名的 Activity/Receiver/Service（tvrdossfnhazz、zfrfmtrrvrizdi、ppjdzsjwawxdvxf 等）掩盖真实入口；application 主题为 Theme.AppCompat.Transparent
- **命中自动化行为模式标签**：`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：展示银行安全组件类伪装如何借简短权威语气（仅 4 个英文单词）替代详细权限说明，降低用户警惕。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | 协同 |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_webview_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_bank_security_module_lure`, `imperative_service_must_be_enabled_desc`
- **对抗规避手法（`evasion_techniques`）**：`native_decrypted_res_raw_stage2`, `twenty_random_component_names`, `short_2char_class_obfuscation`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,740,692 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = b4dadf3553bb82499c4d0b6be96c47c46abc6904b611376d75c844ffb83725c6` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Exobot__b4dadf3553.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,740,692 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,740,692 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, PACKAGE_USAGE_STATS, READ_SMS, RECEIVE_SMS。
<!-- CLAUDE_AUDIT_END -->
