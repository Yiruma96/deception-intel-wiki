---
title: "[sample] Android_Copybara_2026StarPatcherDualLang_5fc08b4c（2026 Copybara Star Patcher跨语种变脸HTML：意语伪装Chrome更新、英语伪装Shizuku集成）"
category: 高危权限诱导
platform: Android
family: Copybara
sha256: 5fc08b4c4197d94016ec27e3cf09d4943891921519b489ade3c9494d71fe4715
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Copybara__5fc08b4c41.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Copybara__5fc08b4c41"
source_pool: Pool02_UTG_NoA11y
package_name: "com.ilmybnlapp.apk"
year: 2026
target_sdk: 33
permission_count: 44
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Copybara与DroidBot与Gigabud与AntiDot跨区远控木马矩阵.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Copybara与DroidBot与Gigabud与AntiDot跨区远控木马矩阵.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Copybara_2026StarPatcherDualLang_5fc08b4c（2026 Copybara Star Patcher跨语种变脸HTML：意语伪装Chrome更新、英语伪装Shizuku集成）

> **一句话画像**：**2026 年** `Copybara` 实样（`com.ilmybnlapp.apk` / `Star Patcher`，44 权限，SDK 33）：同一份本地引导 HTML 按系统语言切换截然不同的身份——**意大利语环境伪装为“Chrome 更新”**、**英语环境伪装为“Shizuku LP 集成工具”**，而无障碍列表却用意大利语杀毒文案掩饰，配合全屏悬浮 WebView 持续催促开启。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `5fc08b4c4197d94016ec27e3cf09d4943891921519b489ade3c9494d71fe4715` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Copybara` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.ilmybnlapp.apk` / `2026` / `SDK 33` / `44 项` |
| 桌面显示名 / 无障碍列表服务名 | `Star Patcher` / `Star Patcher（.backgroundservice，描述为意大利语'保护设备、查找并拦截病毒'）` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `partial_dynamic_or_remote` |
| 体积 | `4,731,711` 字节 |
| 本地 APK 实体路径 | [Copybara__5fc08b4c41.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Copybara__5fc08b4c41.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Copybara__5fc08b4c41.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Copybara__5fc08b4c41/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Copybara__5fc08b4c41`) |
| 挂载主事件档案 | [[[事件] Copybara与DroidBot与Gigabud与AntiDot跨区远控木马矩阵]] |

## 2. 实际攻击手法与静态逆向实证

- **按语言环境动态切换“伪装人格”实证**：解释为何纯英文沙箱与欧洲本地真机看到的攻击诱饵截然不同，`SG` 多语言资源全扫描 + `page-tagger` 运行态审视可全面兜底。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：HTML 内 Chrome Update/Google Chrome 占位符在运行时被替换为自身 label；意大利语版伪装 Chrome 更新、英语版伪装 Shizuku 集成，同一诱导页对不同语言用户呈现不同身份；accessibility_service_config 的 settingsActivity 指向不存在的 com.com.android.rr.main；
- **核心申请链摘要**：以'Chrome 更新/Shizuku LP 集成'为名的本地HTML教学页起手，点按钮即跳系统无障碍设置，并在后台服务与全屏悬浮WebView遮罩层持续催办开启无障碍，系统列表却用意大利语杀毒防护描述伪装。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_WEBVIEW_REMOTE_URL, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_UPDATE_OR_INSTALL, LURE_FAKE_SECURITY_ANTIFRAUD, LURE_DISMISS_SYSTEM_WARNING, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_bilingual_persona_switching_html, android_fullscreen_overlay_webview_nag`
  - 诱导/胁迫机制：`italian_chrome_update_vs_english_shizuku_lp_lure, fullscreen_floating_webview_nag_loop`
  - 规避与对抗特征：`locale_conditioned_completely_different_brand_persona, nonexistent_settingsactivity_a11y_config, leaked_aosp_test_key_44_perms`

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
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 5,169,520 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 5fc08b4c4197d94016ec27e3cf09d4943891921519b489ade3c9494d71fe4715` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Copybara__5fc08b4c41.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 5,169,520 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 5,169,520 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES；内嵌 HTML/JS 资产 12 份。
<!-- CLAUDE_AUDIT_END -->
