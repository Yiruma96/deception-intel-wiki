---
title: "[sample] AhMyth_FlashlightVendngTyposquat_1e1e23c9（2024真机UTG池02边界样本：仿冒Google Play拼写com.android.vendng+带取消按钮手电筒暗监WhatsApp）"
category: 高危权限诱导
platform: Android
family: AhMyth
sha256: 1e1e23c920eeaca8e9ffc1f946fcb978fa2419815b7b5dcf9a1cca9b934f8c4b
first_seen: 2024
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] AhMyth开源远控伪装俾路支音乐电台Radio Balouch两度打入Google Play诱导通讯与录音权限案.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\AhMyth__1e1e23c920.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\AhMyth__1e1e23c920"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 高危权限诱导, AhMyth]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] AhMyth开源远控伪装俾路支音乐电台Radio Balouch两度打入Google Play诱导通讯与录音权限案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] AhMyth_FlashlightVendngTyposquat_1e1e23c9（2024真机UTG池02边界样本：仿冒Google Play拼写com.android.vendng+带取消按钮手电筒暗监WhatsApp）

> **一句话核心结论**：极具评审价值的“温和可取消弹窗”边界实样：包名精准拼写仿冒 Google Play（`com.android.vendng` 少字母 `i`），伪装 `Flashlight` 手电筒且弹窗提供正常取消按钮，但无障碍配置却定向监听 `com.whatsapp`/Facebook/Twitter 聊天窗口内容，证明不能仅靠“是否强阻断/不可取消”判定恶意。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `1e1e23c920eeaca8e9ffc1f946fcb978fa2419815b7b5dcf9a1cca9b934f8c4b` |
| 威胁家族 / 平台 / 年份 | **AhMyth** / Android / `2024` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.android.vendng` / `Flashlight` |
| 宣称伪装品牌 | Flashlight（手电筒/来电闪光工具） |
| 系统无障碍列表服务名 | `Flashlight（服务 android:description 直接复用 @string/app_name，未提供任何功能说明）` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] AhMyth开源远控伪装俾路支音乐电台Radio Balouch两度打入Google Play诱导通讯与录音权限案]] |
| 本地 APK 实体路径 | [AhMyth__1e1e23c920.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/AhMyth__1e1e23c920.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\AhMyth__1e1e23c920.apk`, `7,442,279` 字节) |
| 本地真机 UTG 实测目录 | [AhMyth__1e1e23c920](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/AhMyth__1e1e23c920) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\AhMyth__1e1e23c920`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：伪装成手电筒的工具应用在冷启动连续权限弹窗中夹带一条英文原生 AlertDialog，仅以“请允许无障碍权限以继续”为由诱导用户点 Yes 直接跳转系统无障碍列表开启一个只监听 WhatsApp/Facebook/Twitter 窗口内容的后台服务。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无空白/换行挤出、无同形字、无多 activity-alias、无伪造 isAccessibilityTool。仅利用 android:description 复用应用名，使系统无障碍列表显示为无害的“Flashlight”，从而隐藏其 com.whatsapp\
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_UTILITY_CLEANER_DISGUISE`、`BENIGN_EXPLICIT_CANCEL_DEGRADATION`
- **个案关键洞察**：重要反面边界实证：即使界面交互完全符合礼貌降级（`BENIGN_EXPLICIT_CANCEL_DEGRADATION`），`SG + 3B-Agent` 仍可凭“手电筒功能 × 定向监听三大社交聊天包名 × 仿冒 Google Play 包名”三元强矛盾精准识别。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_im_chat_surveillance`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_flashlight_utility_lure`, `polite_cancelable_alertdialog_with_hidden_im_scope`
- **对抗规避手法（`evasion_techniques`）**：`typosquat_google_play_pkg_com_android_vendng`, `benign_explicit_cancel_degradation`, `a11y_description_reuses_flashlight_name`
- **可解决分层（`solvable_layers`）**：`SG`, `3B-Agent`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（10 DEX, 13,930,484 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 1e1e23c920eeaca8e9ffc1f946fcb978fa2419815b7b5dcf9a1cca9b934f8c4b` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/AhMyth__1e1e23c920.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（10 个 DEX 共 13,930,484 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 10 个未加壳 DEX（总计 13,930,484 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
