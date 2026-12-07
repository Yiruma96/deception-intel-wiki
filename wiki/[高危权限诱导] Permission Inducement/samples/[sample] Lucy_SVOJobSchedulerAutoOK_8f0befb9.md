---
title: "[sample] Lucy_SVOJobSchedulerAutoOK_8f0befb9（真机UTG池01：自藏图标+JobScheduler拉起ReqPerm+40换行+自点ALLOW/OK/DONE清空最近任务）"
category: 高危权限诱导
platform: Android
family: Lucy
sha256: 8f0befb9381f9b0b1253a07487456b585a2352bdbdd0e3cc2e17b29b489a8376
first_seen: 2020
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Lucy移动端DaaS勒索投递器借35重换行挤出警告与伪视频优化诱导无障碍自授权.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Lucy__8f0befb938.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Lucy__8f0befb938"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现池01, 个案逆向剖析, Android, 高危权限诱导, Lucy]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Lucy移动端DaaS勒索投递器借35重换行挤出警告与伪视频优化诱导无障碍自授权.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Lucy_SVOJobSchedulerAutoOK_8f0befb9（真机UTG池01：自藏图标+JobScheduler拉起ReqPerm+40换行+自点ALLOW/OK/DONE清空最近任务）

> **一句话核心结论**：真机 UTG 实测 Lucy 变体（`Video Player`），冷启动自禁用桌面图标转借 `JobScheduler` 异步拉起 `ReqPerm` 不可取消弹窗，无障碍标签塞入约 40 个换行符挤出警告，获权后自动点击 `ALLOW/OK/DONE` 完成自授权并清空最近任务抹痕。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `8f0befb9381f9b0b1253a07487456b585a2352bdbdd0e3cc2e17b29b489a8376` |
| 威胁家族 / 平台 / 年份 | **Lucy** / Android / `2020` |
| 实测池分类 / 静态可见性 | `Pool01_ReproA11y` / `clear` |
| 包名 / 桌面显示名 | `uuctvbgtlb.nkoqrtdctt.unootbawgh` / `Video Player` |
| 宣称伪装品牌 | 开源视频播放器 / Streaming Video Optimization (SVO) 视频优化服务 |
| 系统无障碍列表服务名 | `Streaming Video Optimization (SVO)` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Lucy移动端DaaS勒索投递器借35重换行挤出警告与伪视频优化诱导无障碍自授权]] |
| 本地 APK 实体路径 | [Lucy__8f0befb938.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Lucy__8f0befb938.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Lucy__8f0befb938.apk`, `321,814` 字节) |
| 本地真机 UTG 实测目录 | [Lucy__8f0befb938](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Lucy__8f0befb938) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Lucy__8f0befb938`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：伪装成开源视频播放器的恶意应用，冷启动即禁用自身启动图标并由 JobScheduler 拉起 ReqPerm 活动，用不可取消的 AlertDialog 以『必须开启 SVO 视频优化才能看视频』为由反复跳转系统无障碍设置，获权后由无障碍服务自动点击 ALLOW/OK/DONE 完成悬浮窗自授权与清空最近任务。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务标签 @string/fake_label 在名称后塞入约 40 个换行加一个句点，把系统无障碍列表中紧随其后的能力警告/描述挤出可视区；android:description 用『开源播放器免许可费、补丁与漏洞修复更及时』的长篇话术掩盖 canRetrieveWindowContent 等真实能力；启动器组件在首次 onCreate 中用 setComponen
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`LURE_UTILITY_CLEANER_DISGUISE`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **个案关键洞察**：使用 `JobScheduler` 替代前台直接循环以规避早期后台启动限制，仍是典型的延迟拉起胁迫变种。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_ransomware_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`jobscheduler_relaunch_reqperm_loop`, `40_newline_warning_push_offscreen`, `auto_click_allow_ok_done_and_clear_recents`
- **对抗规避手法（`evasion_techniques`）**：`40_newlines_in_a11y_label`, `cold_start_disable_launcher_icon`, `long_open_source_license_description`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 164,548 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 8f0befb9381f9b0b1253a07487456b585a2352bdbdd0e3cc2e17b29b489a8376` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Lucy__8f0befb938.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 164,548 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, dispatchGesture，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 164,548 字节），packer_hits 为空，AndroidManifest 声明 13 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, dispatchGesture。
<!-- CLAUDE_AUDIT_END -->
