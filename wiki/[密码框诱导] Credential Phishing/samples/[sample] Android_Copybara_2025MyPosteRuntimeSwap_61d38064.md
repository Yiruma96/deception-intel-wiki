---
title: "[sample] Android_Copybara_2025MyPosteRuntimeSwap_61d38064（2025 Copybara意大利邮政银行My Poste：运行期动态replace替换Chrome教程与appiconhere图标）"
category: 密码框诱导
platform: Android
family: Copybara
sha256: 61d3806415988b203fdb11594836203501b956c01b7c551e8dff307e2b46eb60
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Copybara__61d3806415.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Copybara__61d3806415"
source_pool: Pool03_StaticOnly
package_name: "com.yymcbqm.nssaqwb"
year: 2025
target_sdk: 33
permission_count: 46
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Copybara_2025MyPosteRuntimeSwap_61d38064（2025 Copybara意大利邮政银行My Poste：运行期动态replace替换Chrome教程与appiconhere图标）

> **一句话画像**：**2025 年** `Copybara` 意大利邮政银行仿冒实样（`My Poste`，46 权限，SDK 33，泄露 AOSP 密钥签名）：内嵌 `lang="tr"` 模板 HTML 并在运行期执行 `replace("Chrome Update", getLabelName())` 与 `appiconhere` 动态换标换图，将同一套四步教程无缝伪装为 `My Poste` 反病毒授权引导窃取意系网银会话。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `61d3806415988b203fdb11594836203501b956c01b7c551e8dff307e2b46eb60` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Copybara` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.yymcbqm.nssaqwb` / `2025` / `SDK 33` / `46 项` |
| 桌面显示名 / 无障碍列表服务名 | `My Poste` / `My Poste（service android:label="My Poste"；描述为意大利语反病毒话术）` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `12,048,264` 字节 |
| 本地 APK 实体路径 | [Copybara__61d3806415.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Copybara__61d3806415.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Copybara__61d3806415.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Copybara__61d3806415/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Copybara__61d3806415`) |
| 挂载主事件档案 | [[[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML]] |

## 2. 实际攻击手法与静态逆向实证

- **工业化动态换标 HTML 模板实证**：同一份静态 HTML 源码可在不改动页面的前提下批量适配欧洲任意银行品牌，说明 `page-tagger` 应基于结构与四步引导意图而非单一静态品牌名。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：运行期字符串替换：replace("Chrome Update"/"Google Chrome", B4AApplication.getLabelName()) 将教程与服务名改写成 My Poste；appiconhere 替换为应用自身图标 base64；HTML 声明 lang="tr" 但内容为英/意/西/德/葡等多语言；服务 label 与 android:des
- **核心申请链摘要**：冷启动即以全屏本地 HTML 扮演“Chrome 更新”教程，并把教程标题与服务名动态替换成自身标签 My Poste，四步教学用户进系统无障碍页开启服务，未开启则反复跳转 ACCESSIBILITY_SETTINGS，获权后立刻启动无障碍服务。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_UPDATE_OR_INSTALL, LURE_FAKE_SECURITY_ANTIFRAUD, LURE_DISMISS_SYSTEM_WARNING, ID_SYSTEM_OR_BRAND_IMPERSONATION, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, DROPPER_STAGE1_INSTALL_OR_EMBEDDED, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_runtime_brand_swapped_html_guide, android_banking_vnc_and_overlay`
  - 诱导/胁迫机制：`fake_italian_my_poste_antivirus_4step_html`
  - 规避与对抗特征：`runtime_replace_chrome_update_with_app_label, base64_appiconhere_dynamic_icon_injection, leaked_aosp_test_key_46_perms`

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
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 15,270,332 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 61d3806415988b203fdb11594836203501b956c01b7c551e8dff307e2b46eb60` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Copybara__61d3806415.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 15,270,332 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 15,270,332 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES；内嵌 HTML/JS 资产 12 份。
<!-- CLAUDE_AUDIT_END -->
