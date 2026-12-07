---
title: "[sample] SpyNote_DEL0x7F_ControlChar_129ee4f3（2026真机UTG：应用名与无障碍名首字节注入ASCII DEL 0x7F控制符+高仿无障碍顶栏）"
category: 高危权限诱导
platform: Android
family: SpyNote
sha256: 129ee4f3dd5ecd07a3f815616300a2adcd6702239c1ae3e31a3d61cf7913c4cb
first_seen: 2026
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SpyNote__129ee4f3dd.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\SpyNote__129ee4f3dd"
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
# [sample] SpyNote_DEL0x7F_ControlChar_129ee4f3（2026真机UTG：应用名与无障碍名首字节注入ASCII DEL 0x7F控制符+高仿无障碍顶栏）

> **一句话核心结论**：2026 年真机 UTG 实测高对抗 SpyNote 样本（`com.duke.centers`），在桌面名与无障碍服务名首字节注入不可见 ASCII 控制符 `DEL (0x7F)`（`\x7fnered`）致系统列表与授权框渲染异常，同时自绘假系统 `Accessibility Service` 顶栏配 GIF 教学与拒权死循环。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `129ee4f3dd5ecd07a3f815616300a2adcd6702239c1ae3e31a3d61cf7913c4cb` |
| 威胁家族 / 平台 / 年份 | **SpyNote** / Android / `2026` |
| 包名 / 桌面显示名 | `com.duke.centers` / `nered` |
| 宣称伪装品牌 | 伪装为系统级「Accessibility Service / 已安装服务」设置界面，并以「premium feature 解锁」名义自称增值服务提供方 |
| 系统无障碍列表服务名 | `nered（取自 @string/trademarks59，实为 DEL 控制字符 0x7F + "nered"；android:description = "..."）` |
| 静态可见性 / 来源池 | `clear` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |
| 本地 APK 实体路径 | [SpyNote__129ee4f3dd.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__129ee4f3dd.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyNote__129ee4f3dd.apk`, `5,205,461` 字节) |
| 本地真机 UTG 实测目录 | [SpyNote__129ee4f3dd](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/SpyNote__129ee4f3dd) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\SpyNote__129ee4f3dd`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：应用以「解锁高级功能」为诱饵，后台反复弹起一个高仿系统无障碍设置页（假顶栏+假开关+Enable 按钮），点按后直跳系统无障碍设置并指定自身服务，同时把服务名与描述伪造成不可读的 DEL 控制字符与「...」，形成拒权后重跳的死循环。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：1) 应用名、无障碍服务名均以 DEL(0x7F) 控制字符开头，在系统无障碍列表/授权弹窗中渲染为空白或乱码，用户无法识别；2) android:description 仅为 "..."，隐藏真实用途；3) 引导 Activity 的 android:label 设为单个空格；4) 引导页自绘顶栏「Accessibility Service」+ 返回箭头 + 假 toggle 开关，全屏仿系
- **命中自动化行为模式标签**：`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_FAKE_SETTINGS_SCREEN`、`CARRIER_GIF_OR_IMAGE_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_RESTRICTED_SETTINGS_COACHING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`
- **个案关键洞察**：首次在 2026 样本中捕获“首字节 `0x7F` 控制字符注入 + `android:description="..."` + 活动单空格标签”三重 UI 致盲手法，直接支撑在 `SG` 静态清单审核层加入非打印控制字符强拦截规则。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | **直接命中** |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_fake_settings_screen`, `android_full_device_rat`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`background_relaunch_fake_settings_loop`, `unlock_premium_feature_lure`, `gif_coaching_with_fake_switch`
- **对抗规避手法（`evasion_techniques`）**：`ascii_del_0x7f_prefix_control_char_in_label`, `ellipsis_only_a11y_description`, `single_space_activity_label`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 5,352,660 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 129ee4f3dd5ecd07a3f815616300a2adcd6702239c1ae3e31a3d61cf7913c4cb` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__129ee4f3dd.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 5,352,660 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 5,352,660 字节），packer_hits 为空，AndroidManifest 声明 32 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, READ_CONTACTS, READ_SMS, REQUEST_INSTALL_PACKAGES。
<!-- CLAUDE_AUDIT_END -->
