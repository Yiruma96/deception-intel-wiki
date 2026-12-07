---
title: "[sample] Lucy_SVO5sDelayLeetspeak_a4224502（真机UTG池01：数字混写And53roid/Admin53Activity+5秒延迟JobService拉起+40换行）"
category: 高危权限诱导
platform: Android
family: Lucy
sha256: a4224502518b48bc02fe569055dd9cdb5c06b8355625482affcfab15911b9111
first_seen: 2020
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Lucy移动端DaaS勒索投递器借35重换行挤出警告与伪视频优化诱导无障碍自授权.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Lucy__a422450251.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Lucy__a422450251"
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
# [sample] Lucy_SVO5sDelayLeetspeak_a4224502（真机UTG池01：数字混写And53roid/Admin53Activity+5秒延迟JobService拉起+40换行）

> **一句话核心结论**：真机 UTG 实测 Lucy 变体（数字混写 `co1m.andr53oid.gohpat` 与 `Admin53Activity`/`Mon53itor`），冷启动自藏图标后刻意延迟 5 秒经 `JobService` 弹出 SVO 不可取消窗并配 40 行空白换行挤出系统警示，同包内置假 FBI 与美国司法部勒索页面。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `a4224502518b48bc02fe569055dd9cdb5c06b8355625482affcfab15911b9111` |
| 威胁家族 / 平台 / 年份 | **Lucy** / Android / `2020` |
| 实测池分类 / 静态可见性 | `Pool01_ReproA11y` / `clear` |
| 包名 / 桌面显示名 | `co1m.andr53oid.gohpat` / `Video Player` |
| 宣称伪装品牌 | Streaming Video Optimization (SVO) / Android Optimization（伪装的"视频播放优化"工具；同包勒索页面另冒充 FBI 与美国司法部） |
| 系统无障碍列表服务名 | `Streaming Video Optimization (SVO) 后接约 40 行空白换行再以一个句点结尾（@string/fake_label）` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Lucy移动端DaaS勒索投递器借35重换行挤出警告与伪视频优化诱导无障碍自授权]] |
| 本地 APK 实体路径 | [Lucy__a422450251.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Lucy__a422450251.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Lucy__a422450251.apk`, `321,139` 字节) |
| 本地真机 UTG 实测目录 | [Lucy__a422450251](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Lucy__a422450251) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Lucy__a422450251`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：冷启动即自禁用桌面入口，经 JobService/监控服务链在约5秒后拉起 Admin53Activity 不可取消弹窗，以"开启 SVO 才能继续看视频"为由把用户送往系统无障碍页，返回未授权即重弹形成死循环，服务名用几十行空白换行伪装成 Streaming Video Optimization (SVO)。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：fake_label 中插入大量连续换行与空格，把真实用途挤出系统无障碍列表可见区域，仅露出良性名称；android:description 用与无障碍无关的"开源播放器 vs 专有播放器授权"长文填充；类名做数字替换混淆（And53roid/Admin53Activity/Mon53itor/TestJob53Service）；未伪造 isAccessibilityToo
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`
- **个案关键洞察**：至此 `01_复现无障碍页面` 全部 Lucy 样本实现 100% 全量实证覆盖，验证多换行挤出警示在 30–57 行区间的稳定分布。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_ransomware_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`5s_delayed_jobservice_admin53_popup`, `40_newline_warning_push_offscreen`, `fbi_doj_ransom_lockscreen`
- **对抗规避手法（`evasion_techniques`）**：`leetspeak_53_class_and_package_obfuscation`, `40_newlines_in_a11y_label`, `cold_start_disable_launcher_icon`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 163,804 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = a4224502518b48bc02fe569055dd9cdb5c06b8355625482affcfab15911b9111` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Lucy__a422450251.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 163,804 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, dispatchGesture，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 163,804 字节），packer_hits 为空，AndroidManifest 声明 13 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, dispatchGesture。
<!-- CLAUDE_AUDIT_END -->
