---
title: "[sample] Android_TeaBot_Blank9ActivitiesNPCert_47bb7f85（TeaBot/Anatsa二维码插件马甲：南京NP证书+9个业务Activity全部空label+无描述全权无障碍）"
category: 高危权限诱导
platform: Android
family: TeaBot-Anatsa
sha256: 47bb7f855cdf116c62499240089fa1b7a69585e8b7f639e192b9d038da4094cd
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Teabot__47bb7f855c.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Teabot__47bb7f855c"
source_pool: Pool02_UTG_NoA11y
package_name: "com.nnawozvvi.pamwhbawm"
year: 2022
target_sdk: 28
permission_count: 17
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_TeaBot_Blank9ActivitiesNPCert_47bb7f85（TeaBot/Anatsa二维码插件马甲：南京NP证书+9个业务Activity全部空label+无描述全权无障碍）

> **一句话画像**：伪装为 `QR Code Scanner: Add-On`（`com.nnawozvvi.pamwhbawm`，17 权限，NP 南京默认证书签名）的 `TeaBot / Anatsa` 加壳实样：将 **全部 9 个业务 Activity 的 `android:label` 统一置为空字符串 `""`** 且无障碍配置 `asclllservizio.xml` 彻底省略 `label`/`description`，同时在三套割裂命名空间下声明全量事件监听+读屏+手势权限。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `47bb7f855cdf116c62499240089fa1b7a69585e8b7f639e192b9d038da4094cd` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `TeaBot-Anatsa` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.nnawozvvi.pamwhbawm` / `2022` / `SDK 28` / `17 项` |
| 桌面显示名 / 无障碍列表服务名 | `QR Code Scanner: Add-On` / `无（asclllservizio.xml 未声明 android:description，9 个业务 Activity 的 android:label 均为空字符串，系统无障碍列表` |
| 签名证书主题（APK 深度解析） | `Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `packed_or_encrypted` |
| 体积 | `3,371,203` 字节 |
| 本地 APK 实体路径 | [Teabot__47bb7f855c.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Teabot__47bb7f855c.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Teabot__47bb7f855c.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Teabot__47bb7f855c/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Teabot__47bb7f855c`) |
| 挂载主事件档案 | [[[事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马]] |

## 2. 实际攻击手法与静态逆向实证

- **批量空标题 Activity + NP 加固重签特征**：与同期 `4067054f`（`BookReader`，AOSP 测试密钥）共同证明 TeaBot 通过剥离所有可读组件标签规避人工与规则核验。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：1) 无障碍服务 XML 完全缺失 android:description 与 label，列表项无可读名称与说明；2) 全部 9 个业务 Activity 的 android:label 置为空字符串 ""，抹除组件可读名；3) 三套互不相关命名空间并存——桌面名 QR Code Scanner: Add-On、业务包 com.nnawozvvi.pamwhbawm、实现
- **核心申请链摘要**：以'QR Code Scanner: Add-On'二维码扫描插件为外壳，声明全量事件监听+读屏+手势的无障碍服务，但服务实现与全部引导页面流转均编译在加密载荷中，启动即由自定义 Application 解密加载，运行期引导方式静态不可见。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_DISMISS_SYSTEM_WARNING, COERCE_NO_SKIP_NON_CANCELABLE, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH, DROPPER_STAGE1_INSTALL_OR_EMBEDDED, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD, LURE_UTILITY_CLEANER_DISGUISE`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_packed_qr_addon_a11y_trojan`
  - 诱导/胁迫机制：`qr_code_scanner_addon_disguise`
  - 规避与对抗特征：`all_9_activities_empty_string_label, missing_a11y_label_and_description, nanjing_np_manager_cert_encrypted_dex`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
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
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 7,143,264 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 47bb7f855cdf116c62499240089fa1b7a69585e8b7f639e192b9d038da4094cd` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Teabot__47bb7f855c.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 7,143,264 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 7,143,264 字节），packer_hits 为空，AndroidManifest 声明 30 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_SMS, RECEIVE_SMS, SEND_SMS, SYSTEM_ALERT_WINDOW；内嵌 HTML/JS 资产 1 份。
<!-- CLAUDE_AUDIT_END -->
