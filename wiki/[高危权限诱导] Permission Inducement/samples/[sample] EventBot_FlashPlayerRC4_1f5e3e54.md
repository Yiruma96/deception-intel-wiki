---
title: "[sample] EventBot_FlashPlayerRC4_1f5e3e54（真机UTG：假Flash Player RC4解密二阶段+图文截图教学+假System updating旋转动画）"
category: 高危权限诱导
platform: Android
family: EventBot
sha256: 1f5e3e5465c6d10ea80960a908dd75c123a295a4a49edf593f458a6253a3b773
first_seen: 2020
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] EventBot伪装办公软件无障碍监听200家银行与锁屏PIN木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\EventBot__1f5e3e5465.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\EventBot__1f5e3e5465"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, EventBot]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] EventBot伪装办公软件无障碍监听200家银行与锁屏PIN木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] EventBot_FlashPlayerRC4_1f5e3e54（真机UTG：假Flash Player RC4解密二阶段+图文截图教学+假System updating旋转动画）

> **一句话核心结论**：真机 UTG 实测 EventBot 样本，桌面/无障碍/文案三重冒充已停服的 `Flash Player`，启动即 RC4 解密二阶段 DEX，借全屏本地 HTML 截图教学配合 `System updating, please wait...` 假进度动画诱开无障碍，获权后方才启动 200 余款金融应用与锁屏 PIN 监控核心。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `1f5e3e5465c6d10ea80960a908dd75c123a295a4a49edf593f458a6253a3b773` |
| 威胁家族 / 平台 / 年份 | **EventBot** / Android / `2020` |
| 包名 / 桌面显示名 | `com.bf4eba1fcde137.dc20a2a5.bcc9909d03e33ddf0b3d` / `Flash Player` |
| 宣称伪装品牌 | Adobe Flash Player（Android 平台上已不存在该产品，纯属伪造品牌身份） |
| 系统无障碍列表服务名 | `Flash Player` |
| 静态可见性 / 来源池 | `partial_dynamic_or_remote` / `MalRadar_2014_2021` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] EventBot伪装办公软件无障碍监听200家银行与锁屏PIN木马]] |
| 本地 APK 实体路径 | [EventBot__1f5e3e5465.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/EventBot__1f5e3e5465.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\EventBot__1f5e3e5465.apk`, `1,472,591` 字节) |
| 本地真机 UTG 实测目录 | [EventBot__1f5e3e5465](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/EventBot__1f5e3e5465) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\EventBot__1f5e3e5465`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：桌面伪装成 Flash Player，启动即静默起服务并 RC4 解密加载 eventBot 二阶段 DEX，由该载荷在全屏 Activity 内用本地 HTML+截图做“选择 Flash Player 并打开”的分步无障碍开启教学，并以 System updating 假更新动画掩护，无障碍服务开启后才启动核心远控逻辑。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：应用名、无障碍服务 label、引导文案三者统一冒用 Flash Player 品牌；无障碍配置 description 以“不开启就无法正常使用”为由施加功能恐吓；另用 banner_text 的 System updating, please wait... 旋转加载页充当假更新掩护；类名/服务名全为随机小写字母串（erhesr、tblvifn、tvpeqghuln、vkiiukmqt），
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_GIF_OR_IMAGE_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_RESTRICTED_SETTINGS_COACHING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`
- **个案关键洞察**：采用“未获无障碍绝不激活核心监控载荷”的延迟唤醒策略，证明必须在首次无障碍图文教学页阶段即通过 `page-tagger + 3B-Agent` 截断。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | **直接命中** |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_lockscreen_pin_capture`, `android_banking_monitor`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_flash_player_lure`, `screenshot_html_step_by_step_coaching`, `fake_system_updating_spinner_mask`, `functional_coercion_description`
- **对抗规避手法（`evasion_techniques`）**：`rc4_encrypted_stage2_dex`, `randomized_3part_hex_package_name`, `post_grant_core_activation`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,302,132 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 1f5e3e5465c6d10ea80960a908dd75c123a295a4a49edf593f458a6253a3b773` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/EventBot__1f5e3e5465.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,302,132 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,302,132 字节），packer_hits 为空，AndroidManifest 声明 18 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
