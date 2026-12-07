---
title: "[sample] Android_Riltok_GoogleServisesTypoLoop_bbc268ca（Riltok仿Play Market木马：拼写混淆Google Servises+1500ms循环假Google Play崩溃窗）"
category: 高危权限诱导
platform: Android
family: Riltok
sha256: bbc268ca63eeb27e424fec1b3976bab550da304de18e29faff94d9057b1fa25a
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Riltok__bbc268ca63.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Riltok__bbc268ca63"
source_pool: Pool03_StaticOnly
package_name: "com.googleplay"
year: 2019
target_sdk: 19
permission_count: 20
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Riltok银行木马伪装俄欧分类广告客户端循环警告诱开无障碍并自点确认接管默认短信案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Riltok银行木马伪装俄欧分类广告客户端循环警告诱开无障碍并自点确认接管默认短信案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Riltok_GoogleServisesTypoLoop_bbc268ca（Riltok仿Play Market木马：拼写混淆Google Servises+1500ms循环假Google Play崩溃窗）

> **一句话画像**：盗用包名 `com.googleplay`（桌面名 `Play Market`，`Android Debug` 签名，20 权限）的 `Riltok` 实样：后台常驻 1500ms 定时器无限重弹不可取消的“Google Play 服务已停止”假故障窗，将唯一 OK 按钮直导系统无障碍列表诱导开启拼写混淆服务 **`Google Servises`**（`s` 替 `c`），获权即接管默认短信与网银覆盖。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `bbc268ca63eeb27e424fec1b3976bab550da304de18e29faff94d9057b1fa25a` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Riltok` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.googleplay` / `2019` / `SDK 19` / `20 项` |
| 桌面显示名 / 无障碍列表服务名 | `Play Market` / `Google Servises` |
| 签名证书主题（APK 深度解析） | `Common Name: Android Debug, Organization: Android, Country: US` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `1,011,892` 字节 |
| 本地 APK 实体路径 | [Riltok__bbc268ca63.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Riltok__bbc268ca63.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Riltok__bbc268ca63.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Riltok__bbc268ca63/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Riltok__bbc268ca63`) |
| 挂载主事件档案 | [[[事件] Riltok银行木马伪装俄欧分类广告客户端循环警告诱开无障碍并自点确认接管默认短信案]] |

## 2. 实际攻击手法与静态逆向实证

- **高仿包名 + 微错拼服务名 + 1.5 秒循环恐吓**：与 `Anubis`（`Google Start Protect`）、`Ztorg`（`Acccessibility`）共同形成 Android 同形/错拼系统服务名攻击矩阵。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务名拼写错误伪装成 Google Services（Google Servises）；android:description 完全留空，系统无障碍列表不显示任何用途说明；android:label 指向 @string/accessibilityservice_label 而非真实功能名；设备管理 receiver 标签为 Play Market Admin；包名 
- **核心申请链摘要**：冷启动即拉起常驻服务并用 1500ms 定时器循环弹不可取消的"Google Play 服务已停止"假故障框，唯一 OK 按钮直跳系统无障碍设置，返回后无限重弹，直到用户开启伪装成 Google Servises 的恶意无障碍服务。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_UPDATE_OR_INSTALL, LURE_SYSTEM_ERROR_OR_OPTIMIZE, LURE_FAKE_SECURITY_ANTIFRAUD, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_fake_gms_crash_loop, android_typosquat_google_service`
  - 诱导/胁迫机制：`1500ms_non_cancelable_google_play_stopped_dialog`
  - 规避与对抗特征：`typosquat_google_servises_s_for_c, forged_com_googleplay_pkg_and_debug_cert, empty_a11y_description`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验品牌-包名-官方签名强绑定、泄露 AOSP/Debug/全空字段/团伙模板证书（`CR1/CR2`、`CN=Th`、NP 南京）、伪造 `isAccessibilityTool=true`、Manifest 属性名污染、伪字体/伪 JSON 加密载荷、QS Tile 非标准入口及多系统图标别名异常。
  - **HSDR（高敏行为识别）**：拦截 700ms–15s 高频拒权循环跳转、越锁屏透明 Activity、运行期 `DexClassLoader`/`Application.attach` 反射解密、`EXTRA_COMPONENT_NAME` 直达无障碍开关及 Xposed 系统设置篡改。
  - **page-tagger / 3B-Agent（语义研判）**：识别动态换标 HTML、按语种变脸伪装、俄语故意错拼避检、“绕过受限设置”显式教唆按钮及“一词替换型”假系统保护名称，严守良性软件误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,283,144 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = bbc268ca63eeb27e424fec1b3976bab550da304de18e29faff94d9057b1fa25a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Riltok__bbc268ca63.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,283,144 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,283,144 字节），packer_hits 为空，AndroidManifest 声明 26 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
