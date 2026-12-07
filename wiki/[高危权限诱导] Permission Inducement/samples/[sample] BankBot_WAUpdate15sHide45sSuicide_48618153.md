---
title: "[sample] BankBot_WAUpdate15sHide45sSuicide_48618153（2025真机UTG池02：假WhatsApp更新15秒自藏图标+45秒未获权自杀+获权弹更新成功）"
category: 高危权限诱导
platform: Android
family: BankBot
sha256: 48618153df1b2b5be3f83e6e1fa6aa5f517b173b10f3f6e925d1598a22b459e1
first_seen: 2025
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\BankBot__48618153df.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\BankBot__48618153df"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 高危权限诱导, BankBot]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] BankBot_WAUpdate15sHide45sSuicide_48618153（2025真机UTG池02：假WhatsApp更新15秒自藏图标+45秒未获权自杀+获权弹更新成功）

> **一句话核心结论**：2025 年 Pool-02 实测葡语 BankBot 样本（`com.gelini` / 内部 `com.irifix`，`'Atualização WA [4ed5]'`），冷启动以更新 WhatsApp 为名逼开无标签 `AccService`，同时设置 **15 秒自动隐藏桌面图标、45 秒未获权自动退出自杀**对抗动态分析，获权后弹窗宣称“更新成功”完成心理闭环。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `48618153df1b2b5be3f83e6e1fa6aa5f517b173b10f3f6e925d1598a22b459e1` |
| 威胁家族 / 平台 / 年份 | **BankBot** / Android / `2025` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.gelini` / `Atualização WA [4ed5]` |
| 宣称伪装品牌 | WhatsApp（WA）官方更新/升级包 |
| 系统无障碍列表服务名 | `无独立 label（Manifest 未声明 android:label，系统无障碍列表显示为空或继承应用名）` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据]] |
| 本地 APK 实体路径 | [BankBot__48618153df.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BankBot__48618153df.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BankBot__48618153df.apk`, `1,168,015` 字节) |
| 本地真机 UTG 实测目录 | [BankBot__48618153df](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/BankBot__48618153df) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\BankBot__48618153df`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：冷启动即在子线程检测自身无障碍服务未启用后弹出不可取消 AlertDialog，以"更新 WA"为名教用户到系统 Serviços 中开启 AccService 并直跳 ACCESSIBILITY_SETTINGS，同时15秒隐藏桌面图标、45秒未获权自杀，获权后弹"更新成功"完成伪装闭环。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：包名 com.gelini 与代码包 com.irifix 不一致（套壳拼接）；显示名注入随机十六进制标记 [4ed5] 用于批量变体区分；无障碍服务不设 label 使系统列表项显示空白；15秒后 setComponentEnabledSetting 禁用 MainActivity 使桌面图标消失以规避事后追查；全部引导文案以硬编码 Html.fromHtml 拼接，不含
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_RESTRICTED_SETTINGS_COACHING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`
- **个案关键洞察**：“45 秒未授权即自毁/休眠”是典型反沙箱定时逃逸技巧，也进一步量化了为何动态遍历样本库里存在大量未触发案例。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_stage1_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_whatsapp_update_dialog`, `post_grant_update_success_deception`
- **对抗规避手法（`evasion_techniques`）**：`15s_hide_icon_and_45s_self_kill_anti_sandbox`, `missing_a11y_label`, `hex_variant_tag_in_app_name`, `package_vs_code_mismatch`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 952,960 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 48618153df1b2b5be3f83e6e1fa6aa5f517b173b10f3f6e925d1598a22b459e1` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BankBot__48618153df.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 952,960 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, REQUEST_INSTALL_PACKAGES，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 952,960 字节），packer_hits 为空，AndroidManifest 声明 5 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, REQUEST_INSTALL_PACKAGES。
<!-- CLAUDE_AUDIT_END -->
