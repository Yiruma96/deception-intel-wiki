---
title: "[sample] SpyNote_BlockchainBlankEagle_02944967（2026真机UTG池02：假Blockchain空服务名+15/25轮询全屏通知+假com.eagle配置页）"
category: 高危权限诱导
platform: Android
family: SpyNote
sha256: 02944967154e515f87bb411641edd9931ea6b4a4088ab73efe87cbe7b9d5b592
first_seen: 2026
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SpyNote__0294496715.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyNote__0294496715"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 高危权限诱导, SpyNote]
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
# [sample] SpyNote_BlockchainBlankEagle_02944967（2026真机UTG池02：假Blockchain空服务名+15/25轮询全屏通知+假com.eagle配置页）

> **一句话核心结论**：2026 年 Pool-02 实测 SpyNote 样本（`com.fees.claim`，`Blockchain`），内置 Play Store 与 Binance/Blockchain 多重伪装页，无障碍服务名留空、描述仅 `'...'`、`settingsActivity` 指向无效的 `com.eagle.*` 包前缀，并借 15/25 轮询配全屏通知持续强拉高仿设置页。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `02944967154e515f87bb411641edd9931ea6b4a4088ab73efe87cbe7b9d5b592` |
| 威胁家族 / 平台 / 年份 | **SpyNote** / Android / `2026` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.fees.claim` / `Blockchain` |
| 宣称伪装品牌 | Blockchain（区块链/加密钱包，仿 Blockchain.com 品牌，配合 MainActivity 标签 Blockchain、Play Store 标签的 CameraActvity 与 Binance/Crypto/Gate/Trust 等钱包 WebView 界面） |
| 系统无障碍列表服务名 | `（空）—— Manifest 中 AccessService 未设置 android:label，系统『已安装的服务』列表条目名为空/仅显示包名` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |
| 本地 APK 实体路径 | [SpyNote__0294496715.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__0294496715.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyNote__0294496715.apk`, `4,660,698` 字节) |
| 本地真机 UTG 实测目录 | [SpyNote__0294496715](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyNote__0294496715) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyNote__0294496715`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：SpyNote 系样本冒用『Blockchain』品牌，用透明高仿系统无障碍设置页＋后台每轮轮询 15/25 次后全屏通知重拉，强制把空服务名、说明为『...』的 AccessService 塞进用户的无障碍开启流程。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：1) 无障碍服务 label 缺失、description 仅为『...』；2) settingsActivity 指向不存在的 com.eagle.* 包前缀，点击设置必失败；3) 引导 Activity label 为单空格『 』且 excludeFromRecents+Translucent，无最近任务痕迹；4) 双 activity-alias（FirstLaunc
- **命中自动化行为模式标签**：`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_FAKE_SETTINGS_SCREEN`、`CARRIER_GIF_OR_IMAGE_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`LURE_RESTRICTED_SETTINGS_COACHING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`、`ID_MULTI_ALIAS_CAMOUFLAGE`
- **个案关键洞察**：伪造指向不存在包名的 `settingsActivity` 是 CraxsRAT/SpyNote 生成器的高频残留，可直接作为静态家族指纹。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_fake_settings_screen`, `android_full_device_rat`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`transparent_fake_settings_screen`, `15_25_poll_fullscreen_notification_relaunch`
- **对抗规避手法（`evasion_techniques`）**：`missing_a11y_label_and_ellipsis_desc`, `broken_com_eagle_settings_activity`, `single_space_translucent_guide_activity`, `multi_brand_alias_playstore_binance`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 5,388,600 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 02944967154e515f87bb411641edd9931ea6b4a4088ab73efe87cbe7b9d5b592` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__0294496715.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 5,388,600 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 5,388,600 字节），packer_hits 为空，AndroidManifest 声明 32 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, READ_CONTACTS, READ_SMS, REQUEST_INSTALL_PACKAGES。
<!-- CLAUDE_AUDIT_END -->
