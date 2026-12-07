---
title: "[sample] Android_Octo_Base64MultiLangChrome_0a2f1bde（Octo银行木马假Google Chrome：DEX内Base64多语种四步教学HTML+土语无障碍描述）"
category: 密码框诱导
platform: Android
family: Octo
sha256: 0a2f1bdec6df99d0de397ffdd63f1c89341b7bd53fa4dd5868e567109fdd507f
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Octo__0a2f1bdec6.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Octo__0a2f1bdec6"
source_pool: Pool03_StaticOnly
package_name: "com.portnight"
year: 2023
target_sdk: 28
permission_count: 25
attack_surface: ["android_accessibility_trojan", "webview_permission_lure"]
coercion_mechanisms: ["a11y_enablement_tutorial", "fake_google_chrome_brand"]
evasion_techniques: ["base64_html_in_dex", "device_admin_plus_notification_listener"]
solvable_layers: ["SG", "page-tagger", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_Octo_Base64MultiLangChrome_0a2f1bde（Octo银行木马假Google Chrome：DEX内Base64多语种四步教学HTML+土语无障碍描述）

> **一句话画像**：冒充 `Google Chrome` 的 `Octo` 银行木马实样（`com.portnight`，25 权限）：把多语种全屏四步无障碍开启教学 HTML 以 Base64 藏于 DEX 字节码内部避开静态资产检查，并在系统说明沿用特征性土耳其语错拼 **`Erişebilirlik Servisileri Etkinleştirme`**，配合定时重跳与按键屏蔽逼取手势与读屏权。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `0a2f1bdec6df99d0de397ffdd63f1c89341b7bd53fa4dd5868e567109fdd507f` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Octo` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.portnight` / `2023` / `SDK 28` / `25 项` |
| 桌面显示名 / 无障碍列表服务名 | `Google Chrome` / `Google Chrome` |
| 签名证书主题（APK 深度解析） | `Common Name: Unknown, Organizational Unit: Unknown, Organization: Unknown, Locality: Unknown, State/Province: Unknown, Country: Unknown` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `196,083` 字节 |
| 本地 APK 实体路径 | [Octo__0a2f1bdec6.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Octo__0a2f1bdec6.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Octo__0a2f1bdec6.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Octo__0a2f1bdec6/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Octo__0a2f1bdec6`) |
| 挂载主事件档案 | [[[事件] BTMobRat与Mamont与Coper实测Unicode品牌混淆样本]] |

## 2. 实际攻击手法与静态逆向实证

- **跨代同源土语错拼指纹再现**：`Servisileri` 拼写错误与 Wave 18 实测 Octo/Coper 样本完全一致，印证同一地下构建套件长期流转。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：桌面名与无障碍服务标签共用同一字符串资源 @7F030000（Google Chrome），系统无障碍列表条目显示被冒用品牌；android:description 使用土耳其语『Erişebilirlik Servisileri Etkinleştirme』不含品牌与用途说明；服务类名混淆为 com.portnight.p058m；WebView UA 伪装为 iOS C
- **核心申请链摘要**：伪装成 Google Chrome 的恶意样本在冷启动时直接跳系统无障碍已安装服务页，并用 DEX 内 Base64 编码的多语种全屏 WebView 分步教学页（启用服务→打开已下载/已安装服务→找到 Google Chrome→打开开关）配合定时重跳与按键屏蔽强制用户开启具备读取窗口内容与手势执行能力的无障碍服务。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_RESTRICTED_SETTINGS_COACHING, LURE_DISMISS_SYSTEM_WARNING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_dex_base64_webview_a11y_guide, android_banking_overlay_and_vnc`
  - 诱导/胁迫机制：`4_step_downloaded_services_chrome_tutorial, timer_relaunch_plus_key_blocking`
  - 规避与对抗特征：`base64_html_embedded_inside_dex_classes, turkish_misspelled_servisileri_description, unknown_all_fields_cert`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验品牌-包名-官方签名强绑定、泄露 AOSP/Debug/全空字段/团伙模板证书（`CR1/CR2`、`CN=Th`、NP 南京）、伪造 `isAccessibilityTool=true`、Manifest 属性名污染、伪字体/伪 JSON 加密载荷、QS Tile 非标准入口及多系统图标别名异常。
  - **HSDR（高敏行为识别）**：拦截 700ms–15s 高频拒权循环跳转、越锁屏透明 Activity、运行期 `DexClassLoader`/`Application.attach` 反射解密、`EXTRA_COMPONENT_NAME` 直达无障碍开关及 Xposed 系统设置篡改。
  - **page-tagger / 3B-Agent（语义研判）**：识别动态换标 HTML、按语种变脸伪装、俄语故意错拼避检、“绕过受限设置”显式教唆按钮及“一词替换型”假系统保护名称，严守良性软件误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, HSDR, 3B-Agent` — SG 可覆盖登录与无障碍引导文本（password/login/webview），但覆盖层 HTML 不在 assets 中，需在 DEX 内 Base64 或运行时确认。
- **落盘二进制精确校验**：`SHA-256 = 0a2f1bdec6df99d0de397ffdd63f1c89341b7bd53fa4dd5868e567109fdd507f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Octo__0a2f1bdec6.apk)

**实证复核摘要**：Octo 银行木马伪装 Google Chrome，具备无障碍手势注入、通知监听、设备管理与截屏能力；但 APK 资产中无任何覆盖层或登录页，密码框证据仅为字符串，按严苛口径改归后台窃密子轨，覆盖层待 DEX 内 Base64 动态确认。静态边界：单 DEX 未加壳，但 Base64 HTML 与 VNC 不在 ground_truth 字节证据内。

**本地磁盘实测证据锚点**：
- a11y/权限命中含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、dispatchGesture、AccessibilityNodeInfo、MediaProjection、createVirtualDisplay，另含 BIND_DEVICE_ADMIN、READ/RECEIVE/SEND_SMS 与 BIND_NOTIFICATION_LISTENER_SERVICE。
- APK 仅 196,083 字节、11 条目、单 classes.dex，html_assets 为空；ui_pwd_hits 为 password/login/webview，证书 META-INF/octofud.RSA。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称 DEX 内 Base64 四步教学 HTML 与银行覆盖层/VNC，但 ground_truth 的 html_assets 为空、无任何覆盖层页面文件（CRED_NO_OVERLAY），无法字节级确认。
- 该样本的核心欺骗是无障碍权限引导而非凭据输入框，与 [密码框诱导] 分类存在实质偏差。
- 缺 taxonomy/parent 字段（E8-MISSING-*）。
<!-- CLAUDE_AUDIT_END -->
