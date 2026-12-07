---
title: "[sample] APT_Monokle_RootSilentA11y_ccc5736b（俄罗斯STC Monokle APT：XOR二阶段开机先试Root静默写库自授AndroidSecurity无障碍）"
category: APT攻击
platform: Android
family: Monokle
sha256: ccc5736b1eb71a7783bc9fc62a5d16fabda33a306e9a842403ba24c3aac679cd
first_seen: 2019
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Monokle__ccc5736b1e.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Monokle__ccc5736b1e"
attack_surface: ["android-apt-trojanized-app"]
coercion_mechanisms: ["targeted-brand-impersonation"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, APT攻击, Monokle]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: local_android_pool
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] APT_Monokle_RootSilentA11y_ccc5736b（俄罗斯STC Monokle APT：XOR二阶段开机先试Root静默写库自授AndroidSecurity无障碍）

> **一句话核心结论**：俄罗斯 STC **Monokle APT** 实测样本（`Ultra GPS Logger`），将真实间谍逻辑加密于 XOR 二阶段 DEX，在开机/解锁广播后**优先尝试用 Root Shell 直接改写 `enabled_accessibility_services` 静默自授权**，仅在无 Root 时才零 UI 直跳系统设置页诱开冒名为 `AndroidSecurity` 的无描述全能服务。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `ccc5736b1eb71a7783bc9fc62a5d16fabda33a306e9a842403ba24c3aac679cd` |
| 威胁家族 / 平台 / 年份 | **Monokle** / Android / `2019` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.flashlight.ultra.gps.logger` / `Ultra GPS Logger` |
| 宣称伪装品牌 | 伪装为 Android 系统安全更新组件（服务名 AndroidSecurity / AndroidNotificationSecure，命名空间 com.system.security_update，含 com.smartagents.system_service.BackgroundService 动作） |
| 系统无障碍列表服务名 | `AndroidSecurity` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍]] |
| 本地 APK 实体路径 | [Monokle__ccc5736b1e.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Monokle__ccc5736b1e.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Monokle__ccc5736b1e.apk`, `11,702,097` 字节) |
| 本地真机 UTG 实测目录 | [Monokle__ccc5736b1e](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Monokle__ccc5736b1e) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Monokle__ccc5736b1e`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：该应用把真实功能藏在 XOR 二阶段 DEX 中，以标签为 AndroidSecurity 的伪装系统安全服务在开机/解锁广播后先用 root shell 命令静默写入 enabled_accessibility_services 自授权，失败才直接跳系统无障碍设置页，全程没有任何面向用户的引导界面或说明弹窗。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：android:description 完全缺失，系统无障碍列表中只显示名称 AndroidSecurity 而无任何功能说明；无障碍配置使用 typeAllMask + flagIncludeNotImportantViews + canRetrieveWindowContent 最大权限但描述留空；包内混入 com.system.security_update / co
- **命中自动化行为模式标签**：`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`COERCE_NO_SKIP_NON_CANCELABLE`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：代表国家级 APT 对移动终端的“无提示 Root 写库优先 + 降级零文案直跳”双模架构，凸显端侧 `HSDR` 必须监控对 `Settings.Secure` 无障碍键值的非系统进程写入。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | 协同 |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | 辅助 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_root_silent_a11y_grant`, `android_apt_spyware`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`root_silent_settings_secure_write_fallback_jump`, `zero_ui_guidance`
- **对抗规避手法（`evasion_techniques`）**：`xor_encrypted_stage2_dex`, `android_security_system_a11y_impersonation`, `missing_a11y_description`, `boot_unlock_broadcast_trigger`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 5,617,840 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = ccc5736b1eb71a7783bc9fc62a5d16fabda33a306e9a842403ba24c3aac679cd` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Monokle__ccc5736b1e.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 5,617,840 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS，归类为 `apt_spearphish_chain`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 5,617,840 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS；内嵌 HTML/JS 资产 15 份。
<!-- CLAUDE_AUDIT_END -->
