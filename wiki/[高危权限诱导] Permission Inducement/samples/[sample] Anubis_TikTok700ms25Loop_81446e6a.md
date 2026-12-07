---
title: "[sample] Anubis_TikTok700ms25Loop_81446e6a（真机UTG池01：包名直白保留anubis.bot+假TikTok 700ms×25次CLEAR_TASK强拉统计弹窗）"
category: 高危权限诱导
platform: Android
family: Anubis
sha256: 81446e6a6f4439b9add71c175bc37cec08c3dda2ed14fe7374be865dead270d8
first_seen: 2019
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Anubis__81446e6a6f.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Anubis__81446e6a6f"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现池01, 个案逆向剖析, Android, 高危权限诱导, Anubis]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Anubis_TikTok700ms25Loop_81446e6a（真机UTG池01：包名直白保留anubis.bot+假TikTok 700ms×25次CLEAR_TASK强拉统计弹窗）

> **一句话核心结论**：真机 UTG 实测 Anubis 原始构建样本（包名直白残留 `anubis.bot.myapplication`，桌面与服务名冒充 `TikTok`），后台服务每 700ms 以 `NEW_TASK|CLEAR_TASK` 连续 25 次轰炸式强拉无障碍设置页，并借“系统故障需开启统计权限”不可取消弹窗施压。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `81446e6a6f4439b9add71c175bc37cec08c3dda2ed14fe7374be865dead270d8` |
| 威胁家族 / 平台 / 年份 | **Anubis** / Android / `2019` |
| 实测池分类 / 静态可见性 | `Pool01_ReproA11y` / `clear` |
| 包名 / 桌面显示名 | `anubis.bot.myapplication` / `TikTok` |
| 宣称伪装品牌 | TikTok（字节跳动短视频应用），弹窗内以「系统/统计」名义自称，实际为 Anubis 银行木马 |
| 系统无障碍列表服务名 | `TikTok` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层]] |
| 本地 APK 实体路径 | [Anubis__81446e6a6f.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Anubis__81446e6a6f.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Anubis__81446e6a6f.apk`, `381,202` 字节) |
| 本地真机 UTG 实测目录 | [Anubis__81446e6a6f](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Anubis__81446e6a6f) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Anubis__81446e6a6f`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以「TikTok」为显示名和第三方无障碍服务名，由后台定时 Service 每 700ms 检查无障碍启用状态并以 NEW_TASK|CLEAR_TASK 反复强拉系统无障碍设置页（最多 25 次），配合不可取消的「系统故障需开启统计权限」弹窗与获权后 Toast 引导，零说明页、零取消入口地骗取无障碍授权。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务无 android:description（系统列表说明区留空，仅显示伪造的 TikTok 名称）；settingsActivity 残留模板包名 com.example.root.myapplication.MainActivity 指向不存在的组件；全部辅助 Activity 的 android:label="" 使其在最近任务/切换器中无名称；应用主题为 T
- **命中自动化行为模式标签**：`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **个案关键洞察**：700ms 高频 `CLEAR_TASK` 清栈轰炸是典型的拒绝即死循环胁迫模式，`HSDR` 连续两次短间隔重拉即可直接触发拦截。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`700ms_25x_clear_task_settings_bombardment`, `euphemistic_statistics_system_fault_dialog`
- **对抗规避手法（`evasion_techniques`）**：`missing_a11y_description`, `residual_template_settings_activity`, `unobfuscated_anubis_bot_package`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 307,596 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 81446e6a6f4439b9add71c175bc37cec08c3dda2ed14fe7374be865dead270d8` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Anubis__81446e6a6f.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 307,596 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, PACKAGE_USAGE_STATS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 307,596 字节），packer_hits 为空，AndroidManifest 声明 23 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS, RECEIVE_SMS。
<!-- CLAUDE_AUDIT_END -->
