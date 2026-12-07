---
title: "[sample] APT_DoNot_InstantAppsSingleBtn_89209624（南亚DoNot APT-C-35实样：冒用Google Play Services Instant Apps单按钮逼开跨应用键录无障碍）"
category: APT攻击
platform: Android
family: DoNot-APT-C-35
sha256: 89209624cd354749a520bff574eb1d1f73ef6f17727ccf530c6c3ab71e9408dc
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\donot__89209624cd.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\donot__89209624cd"
source_pool: Pool03_StaticOnly
package_name: "com.system.android.gservicechat"
year: 2018
target_sdk: 22
permission_count: 22
attack_surface: ["android-apt-trojanized-app"]
coercion_mechanisms: ["targeted-brand-impersonation"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] APT_DoNot_InstantAppsSingleBtn_89209624（南亚DoNot APT-C-35实样：冒用Google Play Services Instant Apps单按钮逼开跨应用键录无障碍）

> **一句话画像**：南亚定向间谍组织 **DoNot Team（APT-C-35）** 22 权限实样（`com.system.android.gservicechat`，`Android Debug` 签名）：将应用名、无障碍标签与说明统一冒充为 **`Google Play Services Instant Apps`**，冷启动弹出不可取消单按钮 `AlertDialog` 一步直跳设置页，获权后立即实施跨应用实时输入窃听。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `89209624cd354749a520bff574eb1d1f73ef6f17727ccf530c6c3ab71e9408dc` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Android` / `DoNot-APT-C-35` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.system.android.gservicechat` / `2018` / `SDK 22` / `22 项` |
| 桌面显示名 / 无障碍列表服务名 | `Google Play Services Instant Apps` / `Google Play Services Instant Apps` |
| 签名证书主题（APK 深度解析） | `Common Name: Android Debug, Organization: Android, Country: US` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `1,418,168` 字节 |
| 本地 APK 实体路径 | [donot__89209624cd.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/donot__89209624cd.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\donot__89209624cd.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/donot__89209624cd/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\donot__89209624cd`) |
| 挂载主事件档案 | [[[APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案]] |

## 2. 实际攻击手法与静态逆向实证

- **DoNot Team 标准化单按钮谷歌服务冒充产线实证**：与 Wave 19 `StealJob`（`745fdbf7`）及 Wave 22 `5e8f9569` 形成该组织面向南亚政军目标的连续样本谱系。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无空白/换行/同形字/多 activity-alias/伪造 isAccessibilityTool；伪装手法为直接复用 app_name 作为无障碍服务 label 与 android:description，使系统无障碍列表与授权页均显示 Google 品牌名，而包名为 com.system.android.gservicechat
- **核心申请链摘要**：冷启动检测无障碍未开启即以不可取消的单按钮 AlertDialog 冒用 Google Play Services 名义索权，点击后一步直跳系统无障碍设置页，获权后服务即转为跨应用输入记录。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_SYSTEM_A11Y_DESCRIPTION, COERCE_NO_SKIP_NON_CANCELABLE, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_google_instant_apps_impersonation, android_accessibility_cross_app_keylogger`
  - 诱导/胁迫机制：`cold_start_single_button_google_instant_apps_dialog`
  - 规避与对抗特征：`android_debug_cert_spoofing_google_play_instant_apps, unified_app_name_label_and_description`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验品牌-包名-官方签名强绑定、泄露 AOSP/Debug/全空字段/团伙模板证书（`CR1/CR2`、`CN=Th`、NP 南京）、伪造 `isAccessibilityTool=true`、Manifest 属性名污染、伪字体/伪 JSON 加密载荷、QS Tile 非标准入口及多系统图标别名异常。
  - **HSDR（高敏行为识别）**：拦截 700ms–15s 高频拒权循环跳转、越锁屏透明 Activity、运行期 `DexClassLoader`/`Application.attach` 反射解密、`EXTRA_COMPONENT_NAME` 直达无障碍开关及 Xposed 系统设置篡改。
  - **page-tagger / 3B-Agent（语义研判）**：识别动态换标 HTML、按语种变脸伪装、俄语故意错拼避检、“绕过受限设置”显式教唆按钮及“一词替换型”假系统保护名称，严守良性软件误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,196,344 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 89209624cd354749a520bff574eb1d1f73ef6f17727ccf530c6c3ab71e9408dc` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/donot__89209624cd.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,196,344 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS，归类为 `apt_spearphish_chain`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,196,344 字节），packer_hits 为空，AndroidManifest 声明 22 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
