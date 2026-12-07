---
title: "[sample] SpyMax_VoidPubgHackZeroGuide_c585e17b（真机UTG池02：假PUBG外挂Void PubgHack零引导页+动态C2读屏与远程摄像头）"
category: 高危权限诱导
platform: Android
family: SpyMax
sha256: c585e17bddd707a7fbc777cf539b6fa748f3c0eaf6a765879a22744d876b9fc4
first_seen: 2022
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SpyMax__c585e17bdd.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyMax__c585e17bdd"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 高危权限诱导, SpyMax]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] SpyMax_VoidPubgHackZeroGuide_c585e17b（真机UTG池02：假PUBG外挂Void PubgHack零引导页+动态C2读屏与远程摄像头）

> **一句话核心结论**：Pool-02 实测游戏外挂社工主题 SpyMax 样本（`package.name.suffix`，`'Void PubgHack'`），应用内零引导文案，依赖外部社群/视频教程诱导游戏玩家自行前往系统设置开启无描述无障碍服务，冷启动即藏图标并连 `sabanjm2[.]ddns[.]net:7771` 开启全量读屏与远程摄像头。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `c585e17bddd707a7fbc777cf539b6fa748f3c0eaf6a765879a22744d876b9fc4` |
| 威胁家族 / 平台 / 年份 | **SpyMax** / Android / `2022` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `package.name.suffix` / `Void PubgHack` |
| 宣称伪装品牌 | PUBG（com.tencent.ig）作弊/外挂工具 |
| 系统无障碍列表服务名 | `Void PubgHack` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马]] |
| 本地 APK 实体路径 | [SpyMax__c585e17bdd.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyMax__c585e17bdd.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyMax__c585e17bdd.apk`, `37,679` 字节) |
| 本地真机 UTG 实测目录 | [SpyMax__c585e17bdd](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyMax__c585e17bdd) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyMax__c585e17bdd`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：伪装为 PUBG 外挂 Void PubgHack，无任何无障碍引导页与用途说明，靠用户自行在系统设置开启唯一无描述的无障碍服务，获权后由 C2 sabanjm2.ddns.net:7771 下发指令开启全量界面文本读屏外发并可远程启动摄像头。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务未配置 android:description，系统列表无任何用途说明；服务类名/包名全为随机小写串（package.name.xfcsmhyqynpchfebulknuveqofbxhosbp10872）；字符串资源名亦随机化；冷启动后用 setComponentEnabledSetting(...,2) 禁用自身 Launcher 组件隐藏图标；WebView
- **命中自动化行为模式标签**：`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_UTILITY_CLEANER_DISGUISE`、`COERCE_NO_SKIP_NON_CANCELABLE`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`、`TRIG_COLD_START_BLOCK`
- **个案关键洞察**：典型“场外教程导流（应用内零诱导 UI）”边界案例：证明不能仅依赖应用内弹窗检测，需由 `SG`（外挂名 + 隐藏图标 + 零描述全权无障碍）与 `HSDR` 兜底。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | 辅助 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_full_device_rat`, `android_camera_surveillance`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_pubg_game_cheat_social_lure`
- **对抗规避手法（`evasion_techniques`）**：`zero_in_app_a11y_guide_ui`, `missing_a11y_description`, `cold_start_hide_icon`, `ddns_c2_port_7771`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 44,012 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = c585e17bddd707a7fbc777cf539b6fa748f3c0eaf6a765879a22744d876b9fc4` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyMax__c585e17bdd.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 44,012 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, SYSTEM_ALERT_WINDOW，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 44,012 字节），packer_hits 为空，AndroidManifest 声明 28 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
