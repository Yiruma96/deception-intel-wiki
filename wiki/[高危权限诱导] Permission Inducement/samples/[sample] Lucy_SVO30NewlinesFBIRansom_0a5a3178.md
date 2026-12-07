---
title: "[sample] Lucy_SVO30NewlinesFBIRansom_0a5a3178（真机UTG池01：SVO视频优化+30换行挤出警示+获权自点悬浮窗铺路FBI勒索全屏页）"
category: 高危权限诱导
platform: Android
family: Lucy
sha256: 0a5a317859cc0cb52fbf80cb8fce9916cc113193fb56231711cc83a44601ba91
first_seen: 2020
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Lucy移动端DaaS勒索投递器借35重换行挤出警告与伪视频优化诱导无障碍自授权.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Lucy__0a5a317859.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Lucy__0a5a317859"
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
# [sample] Lucy_SVO30NewlinesFBIRansom_0a5a3178（真机UTG池01：SVO视频优化+30换行挤出警示+获权自点悬浮窗铺路FBI勒索全屏页）

> **一句话核心结论**：真机 UTG 实测 Lucy 勒索投递器（`Video Player`），以开启 `Streaming Video Optimization (SVO)` 为借口循环弹窗并在无障碍标签后填 30 余行空行与句点挤出系统警示，获权后自动点击授予悬浮窗权限以锁定屏幕弹出假 FBI 罚款勒索页。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `0a5a317859cc0cb52fbf80cb8fce9916cc113193fb56231711cc83a44601ba91` |
| 威胁家族 / 平台 / 年份 | **Lucy** / Android / `2020` |
| 实测池分类 / 静态可见性 | `Pool01_ReproA11y` / `clear` |
| 包名 / 桌面显示名 | `wcqrucdpzh.otstodvvsm.vrbnjqrsrr` / `Video Player` |
| 宣称伪装品牌 | 开源视频播放器 + 系统优化组件「Streaming Video Optimization (SVO)」 |
| 系统无障碍列表服务名 | `Streaming Video Optimization (SVO) 后接约30行空行与空格，末尾一个「.」` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Lucy移动端DaaS勒索投递器借35重换行挤出警告与伪视频优化诱导无障碍自授权]] |
| 本地 APK 实体路径 | [Lucy__0a5a317859.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Lucy__0a5a317859.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Lucy__0a5a317859.apk`, `318,682` 字节) |
| 本地真机 UTG 实测目录 | [Lucy__0a5a317859](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Lucy__0a5a317859) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Lucy__0a5a317859`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以「Video Player」为壳，冷启动即弹不可取消弹窗谎称需开启 Streaming Video Optimization (SVO) 才能继续播放视频，跳转系统无障碍页，返回未授权就无限重弹，并在获权后借无障碍自动点击替用户通过悬浮窗授权、关闭系统警告，实为后续 FBI 勒索全屏页铺路
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：1) @string/fake_label 用大量换行+空格把系统「可读取屏幕全部内容」警告挤出无障碍列表可视区，只留「Streaming Video Optimization (SVO) .」；2) android:description 用大段开源播放器/隐私与补丁优势的良性文案稀释真实用途；3) 应用名 Video Player 与 JobService 标签 Wor
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`LURE_DISMISS_SYSTEM_WARNING`、`LURE_PRIVACY_GUARANTEE_CLAIM`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`、`ID_MULTI_ALIAS_CAMOUFLAGE`
- **个案关键洞察**：清晰打通“无障碍诱导 → 自点悬浮窗自授权 → FBI 勒索锁屏变现”三步移动端勒索完整链路。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_ransomware_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_svo_video_optimization_lure`, `30_newline_warning_push_offscreen`, `auto_click_overlay_grant_for_fbi_ransom`
- **对抗规避手法（`evasion_techniques`）**：`30_newlines_in_a11y_label`, `long_open_source_player_essay_description`, `multi_alias_camouflage`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 156,444 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 0a5a317859cc0cb52fbf80cb8fce9916cc113193fb56231711cc83a44601ba91` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Lucy__0a5a317859.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 156,444 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, dispatchGesture，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 156,444 字节），packer_hits 为空，AndroidManifest 声明 13 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, dispatchGesture。
<!-- CLAUDE_AUDIT_END -->
