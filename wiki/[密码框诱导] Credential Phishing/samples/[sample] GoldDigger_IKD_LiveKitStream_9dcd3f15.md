---
title: "[sample] GoldDigger_IKD_LiveKitStream_9dcd3f15（2025真机UTG池02：印尼电子身份证伪造isAccessibilityTool+LiveKit实时音视频录屏回传）"
category: 密码框诱导
platform: Android
family: GoldDigger
sha256: 9dcd3f15b7212de5b1163404fee57ea292abd0bb5992c7ba2b054fe384a2b93b
first_seen: 2025
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\GoldDigger__9dcd3f15b7.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GoldDigger__9dcd3f15b7"
attack_surface: ["android_accessibility_overlay", "android_device_admin"]
coercion_mechanisms: ["a11y_overlay_credential_capture", "device_admin_lock_persistence"]
evasion_techniques: ["libdpt_packer_protection", "obfuscated_cert_alias"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 密码框诱导, GoldDigger]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: local_android_pool
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密.md"
deception_subtype: mobile_banking_overlay
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] GoldDigger_IKD_LiveKitStream_9dcd3f15（2025真机UTG池02：印尼电子身份证伪造isAccessibilityTool+LiveKit实时音视频录屏回传）

> **一句话核心结论**：2025 年 **GoldDigger** 印尼政务身份样本（`Identitas Kependudukan Digital`），伪造 `isAccessibilityTool="true"` 规避 Android 13+ 受限警示，通过 `Splash→CheckPermission→TransplentPermission→Activation` 四步诱权后启用商业音视频框架 **LiveKit** 实时推流受害者屏幕、麦克风与摄像头。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `9dcd3f15b7212de5b1163404fee57ea292abd0bb5992c7ba2b054fe384a2b93b` |
| 威胁家族 / 平台 / 年份 | **GoldDigger** / Android / `2025` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `packed_or_encrypted` |
| 包名 / 桌面显示名 | `com.udadwn.dnfenu.jjmck.dismo` / `Identitas Kependudukan Digital` |
| 宣称伪装品牌 | 印尼政府数字人口身份应用 Identitas Kependudukan Digital（官方电子身份证/IKD） |
| 系统无障碍列表服务名 | `Identitas Kependudukan Digital` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密]] |
| 本地 APK 实体路径 | [GoldDigger__9dcd3f15b7.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GoldDigger__9dcd3f15b7.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GoldDigger__9dcd3f15b7.apk`, `18,089,669` 字节) |
| 本地真机 UTG 实测目录 | [GoldDigger__9dcd3f15b7](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/GoldDigger__9dcd3f15b7) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GoldDigger__9dcd3f15b7`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：该样本以印尼官方政务身份应用「Identitas Kependudukan Digital」为外壳，用壳+加密资产隐藏真实代码，无障碍服务同样冒用该品牌名并自声明 isAccessibilityTool=true，配合 Splash→CheckPermission→TransplentPermission→Activation 的假激活流程诱导用户开启无障碍，随后由录屏/录音/摄像头/LiveKit 服务链回传数据。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：包名 com.udadwn.dnfenu.jjmck.dismo 与品牌完全无关；类名/包名混淆为三串 32 位十六进制（cb310a0d…、c67f205d…、c015e644…）；AndroidManifest 中无障碍配置显式声明 isAccessibilityTool=true 以伪装成合规无障碍工具并压制系统敏感数据访问警告；多个 activity-alias（A
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_MULTI_ALIAS_CAMOUFLAGE`、`ID_FAKE_IS_ACCESSIBILITY_TOOL`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：滥用合法 WebRTC/LiveKit 音视频 SDK 实现毫秒级远程监控与人脸核身劫持，代表 2025–2026 东南亚金融木马的高阶演进形态。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | **直接命中** |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_livekit_realtime_av_stream`, `android_banking_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_indonesia_ikd_activation_chain`, `overlay_stacked_on_settings`
- **对抗规避手法（`evasion_techniques`）**：`forged_is_accessibility_tool_true`, `triple_32char_hex_class_obfuscation`, `livekit_webrtc_exfil_channel`, `multi_alias_camouflage`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — libdpt 加壳（assets 四架构 libdpt.so），DEX 行为无法静态展开，按静态边界禁止盲标 SG；login/cvv 字符串仅为边界内的线索。
- **落盘二进制精确校验**：`SHA-256 = 9dcd3f15b7212de5b1163404fee57ea292abd0bb5992c7ba2b054fe384a2b93b` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GoldDigger__9dcd3f15b7.apk)

**实证复核摘要**：GoldDigger 系 Android 银行覆盖层样本在无障碍、设备管理和短信权限方面的能力面经实测成立；libdpt 壳保护下，LiveKit 回传、伪造 isAccessibilityTool 等行为断言未获直接核验，证据应降至仅以清单和字符串为依据。

**本地磁盘实测证据锚点**：
- 清单命中 BIND_ACCESSIBILITY_SERVICE、SYSTEM_ALERT_WINDOW、BIND_DEVICE_ADMIN、READ_SMS、SEND_SMS、QUERY_ALL_PACKAGES 等，权限面与凭据覆盖、短信窃取攻击一致
- packer_hits=['libdpt']，assets/vwwwwwvwww 四架构 libdpt.so 齐备；ui_pwd_hits 含 login/cvv，凭据 UI 字符串在壳保护下仍可提取

**自查纠偏记录（较旧版报告修正项）**：
- packer_hits=['libdpt']，MD 的 LiveKit 实时音视频回传与伪造 isAccessibilityTool 断言未见 ground_truth 直接字段支撑
- ground_truth so_files 可见清单（20 项截断）未列出 LiveKit 相关库，既不能核验也不能否定
- MD solvable_layers 含 SG/page-tagger，与壳保护、无 html 资产的事实不符
<!-- CLAUDE_AUDIT_END -->
