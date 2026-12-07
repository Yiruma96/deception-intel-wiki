---
title: "[sample] APT_StealJob_FakeAutoUninstallTrap_745fdbf7（DoNot APT-C-35 StealJob：假机型兼容检测→3.5秒切无障碍索权→假自动卸载藏图标持续窃密）"
category: APT攻击
platform: Android
family: StealJob
sha256: 745fdbf7c78d971e0e82ee22861fc6279301aaae1683b7f5c06babc5bafd94ac
first_seen: 2019
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\StealJob__745fdbf7c7.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\StealJob__745fdbf7c7"
attack_surface: ["android-apt-trojanized-app"]
coercion_mechanisms: ["targeted-brand-impersonation"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, APT攻击, StealJob]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: local_android_pool
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] APT_StealJob_FakeAutoUninstallTrap_745fdbf7（DoNot APT-C-35 StealJob：假机型兼容检测→3.5秒切无障碍索权→假自动卸载藏图标持续窃密）

> **一句话核心结论**：**DoNot APT-C-35 StealJob** 心理陷阱教科书样本（`com.update.android.v2.test3`，`Update Service`）：冷启动先演 3.5 秒 `Checking <机型> Compatibility` 假兼容检测，再原地变脸逼开无障碍，返回后一律弹出**“机型不支持、正在自动卸载”**假界面并在 2 秒后隐藏桌面图标，令受害者深信已卸载实则无障碍持续后台窃密。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `745fdbf7c78d971e0e82ee22861fc6279301aaae1683b7f5c06babc5bafd94ac` |
| 威胁家族 / 平台 / 年份 | **StealJob** / Android / `2019` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.update.android.v2.test3` / `Update Service` |
| 宣称伪装品牌 | 冒充系统/厂商的『更新服务』与设备兼容性检测程序，并在索权文案中以自身名 Update Service 作为需要无障碍权限的系统组件 |
| 系统无障碍列表服务名 | `Update Service（CoreAccessibilityService 未配置 android:label，系统无障碍列表回落显示 application android:label=@string/app_name 即 'Update Service'；亦无 android:description）` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案]] |
| 本地 APK 实体路径 | [StealJob__745fdbf7c7.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/StealJob__745fdbf7c7.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\StealJob__745fdbf7c7.apk`, `4,499,895` 字节) |
| 本地真机 UTG 实测目录 | [StealJob__745fdbf7c7](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/StealJob__745fdbf7c7) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\StealJob__745fdbf7c7`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：冷启动即以不可取消的『Checking <机型> Compatibility』伪兼容检测弹窗开局，3.5 秒后把同一弹窗改成索要无障碍权限的文案并一键跳转 ACCESSIBILITY_SETTINGS；无论用户是否授权，返回后一律进入『机型不支持、正在自动卸载』的假卸载页，并在 2 秒后禁用自身启动组件抹掉桌面图标，实现『已卸载』假象下继续由无障碍服务窃取输入事件。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务故意不配置 android:label/android:description，使系统无障碍列表只显示与系统更新服务同名的 'Update Service'；strings.xml 中写好却从未被 myserviceconfig 引用的隐私承诺 'We use this service to access notifications intended for th
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`
- **个案关键洞察**：“假自动卸载心理闭环”极易骗过普通用户甚至部分人工排查人员；`HSDR` 监测无障碍开启后应用立即调用 `setComponentEnabledSetting(DISABLED)` 即可秒级抓获此类心理障眼法。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | **直接命中** |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_apt_spyware`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_device_compatibility_check_3_5s_morph`, `fake_unsupported_auto_uninstalling_screen`
- **对抗规避手法（`evasion_techniques`）**：`2s_launcher_disable_creating_uninstalled_illusion`, `missing_a11y_label_and_description`, `unused_privacy_promise_decoy_string`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 8,203,072 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 745fdbf7c78d971e0e82ee22861fc6279301aaae1683b7f5c06babc5bafd94ac` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/StealJob__745fdbf7c7.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 8,203,072 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, RECEIVE_SMS，归类为 `apt_spearphish_chain`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 8,203,072 字节），packer_hits 为空，AndroidManifest 声明 21 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, RECEIVE_SMS。
<!-- CLAUDE_AUDIT_END -->
