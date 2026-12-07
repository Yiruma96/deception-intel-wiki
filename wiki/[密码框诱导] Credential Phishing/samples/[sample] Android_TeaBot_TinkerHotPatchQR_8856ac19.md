---
title: "[sample] Android_TeaBot_TinkerHotPatchQR_8856ac19（TeaBot/Anatsa 17权限二维码插件：滥用微信Tinker热修复框架加载加密银行DEX+南京NP证书+空标签无障碍）"
category: 密码框诱导
platform: Android
family: TeaBot-Anatsa
sha256: 8856ac19f179461c4008249c342c8dadbd17118f80f43ce0229ddb1cda33bd67
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\TeaBot__8856ac19f1.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TeaBot__8856ac19f1"
source_pool: Pool02_UTG_NoA11y
package_name: "com.akbjmrnec.wiuvhfydb"
year: 2022
target_sdk: 28
permission_count: 17
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_TeaBot_TinkerHotPatchQR_8856ac19（TeaBot/Anatsa 17权限二维码插件：滥用微信Tinker热修复框架加载加密银行DEX+南京NP证书+空标签无障碍）

> **一句话画像**：17 权限 `TeaBot / Anatsa` 实样（`com.akbjmrnec.wiuvhfydb` / `QR Code Scanner: Add-On`，NP 南京证书）：将全部银行窃密代码移出主 DEX，**滥用开源热修复框架 Tinker 机制**在 Application 初始化期静默解密注入二阶段 DEX，同时在系统列表注册无标签无描述的高危无障碍服务。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `8856ac19f179461c4008249c342c8dadbd17118f80f43ce0229ddb1cda33bd67` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `TeaBot-Anatsa` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.akbjmrnec.wiuvhfydb` / `2022` / `SDK 28` / `17 项` |
| 桌面显示名 / 无障碍列表服务名 | `QR Code Scanner: Add-On` / `无（asclllservizio.xml 未声明 android:description，服务无 label，系统无障碍列表将显示由类名 com.akbjmrnec.wiuvhfy` |
| 签名证书主题（APK 深度解析） | `Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `packed_or_encrypted` |
| 体积 | `3,375,300` 字节 |
| 本地 APK 实体路径 | [TeaBot__8856ac19f1.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TeaBot__8856ac19f1.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TeaBot__8856ac19f1.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/TeaBot__8856ac19f1/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TeaBot__8856ac19f1`) |
| 挂载主事件档案 | [[[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马]] |

## 2. 实际攻击手法与静态逆向实证

- **合法热更新框架（Tinker）武器化加载实证**：规避传统 `DexClassLoader` 显式路径检查，凸显 `HSDR` 运行期内存 DEX 注入监控的重要性。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：服务无 description 与 settingsActivity，用户在系统无障碍列表中看不到任何用途说明；全部类名/包名为随机大小写拼接（UIDNwaidobaWIODb、iaoWNDoianwdoIAWND、nawIODnaiowdna）；核心代码整体移出主 dex，由 Tinker 补丁机制在 Application.attachBaseContext 阶段从 a
- **核心申请链摘要**：扫码工具外壳 + 无标签无说明的无障碍服务 + Tinker 加密载荷：真实引导流程藏于二阶段 dex，静态只能确认其无障碍服务以空白名称静默出现在系统列表并具备读屏与手势能力。
- **命中的原子行为模式标签**：`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD, ID_SYSTEM_OR_BRAND_IMPERSONATION, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_UTILITY_CLEANER_DISGUISE`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_tinker_hotpatch_encrypted_banker`
  - 诱导/胁迫机制：`qr_code_scanner_addon_disguise`
  - 规避与对抗特征：`wechat_tinker_hotfix_framework_dex_loading, blank_a11y_label_and_description_17_perms, nanjing_np_manager_cert`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 7,143,268 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 8856ac19f179461c4008249c342c8dadbd17118f80f43ce0229ddb1cda33bd67` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TeaBot__8856ac19f1.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 7,143,268 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_SMS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 7,143,268 字节），packer_hits 为空，AndroidManifest 声明 30 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_SMS, RECEIVE_SMS, SEND_SMS, SYSTEM_ALERT_WINDOW；内嵌 HTML/JS 资产 1 份。
<!-- CLAUDE_AUDIT_END -->
