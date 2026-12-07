---
title: "[sample] Android_EventBot_FontTTFPayload12Perm_80854d5c（EventBot 12权限金融窃密木马：RC4载荷伪装assets/fonts/default.ttf+15秒循环系统级弹窗）"
category: 密码框诱导
platform: Android
family: EventBot
sha256: 80854d5c3571a7952059893135cca2653449607258a61200112158e7b4181b05
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\EventBot__80854d5c35.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\EventBot__80854d5c35"
source_pool: Pool03_StaticOnly
package_name: "com.example.eventbot"
year: 2020
target_sdk: 21
permission_count: 12
attack_surface: ["a11y_keylogging_stealer", "sms_otp_interception"]
coercion_mechanisms: ["fake_antivirus_a11y_coercion", "15s_infinite_relaunch_popup"]
evasion_techniques: ["rc4_payload_as_font_asset", "aosp_test_key_signing"]
solvable_layers: ["SG", "3B-Agent"]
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
# [sample] Android_EventBot_FontTTFPayload12Perm_80854d5c（EventBot 12权限金融窃密木马：RC4载荷伪装assets/fonts/default.ttf+15秒循环系统级弹窗）

> **一句话画像**：仅申领 **12 项权限**的经典金融监听木马 `EventBot`（`com.example.eventbot` / `Antivirus`，泄露 AOSP 测试密钥签名）：核心载荷 RC4 加密伪装成字体文件 **`assets/fonts/default.ttf`**，点击桌面图标后主界面立即退出，每 15 秒弹出不可取消系统级 WebView 两步截图教程逼开无障碍并获权后全屏遮挡防撤权。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `80854d5c3571a7952059893135cca2653449607258a61200112158e7b4181b05` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `EventBot` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.example.eventbot` / `2020` / `SDK 21` / `12 项` |
| 桌面显示名 / 无障碍列表服务名 | `Antivirus` / `Antivirus` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `2,060,441` 字节 |
| 本地 APK 实体路径 | [EventBot__80854d5c35.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/EventBot__80854d5c35.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\EventBot__80854d5c35.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/EventBot__80854d5c35/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\EventBot__80854d5c35`) |
| 挂载主事件档案 | [[[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马]] |

## 2. 实际攻击手法与静态逆向实证

- **字体文件藏加密载荷 + 12 权限极简轮廓**：伪装字体 `.ttf` 实为 RC4 加密 JAR 载荷，与 Wave 22 `Ghimob`（AndroidX 字体资源键藏密文）遥相呼应，揭露资产文件魔数伪装的普遍性。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：包名为无关的 com.example.eventbot 而显示名伪装 Antivirus；无障碍服务 android:label 复用 app_name；核心载荷 RC4 加密藏于 assets/fonts/default.ttf（伪装字体文件）；桌面图标点击后 MainActivity 立即 finish() 不留界面；banner_text 提供“System upda
- **核心申请链摘要**：以“Antivirus 杀毒软件必须开启”为话术，在系统级不可取消的 WebView AlertDialog 中展示两步截图教程，点击唯一按钮直跳无障碍设置，未授权则每 15 秒无限循环重拉，获权后锁定任务并全屏悬浮遮挡防撤权
- **命中的原子行为模式标签**：`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_GIF_OR_IMAGE_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_UPDATE_OR_INSTALL, LURE_FAKE_SECURITY_ANTIFRAUD, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_SYSTEM_OR_BRAND_IMPERSONATION, DROPPER_STAGE1_INSTALL_OR_EMBEDDED, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_system_alert_webview_tutorial, android_financial_keystroke_stealer`
  - 诱导/胁迫机制：`fake_antivirus_mandatory_a11y_alert, 15s_infinite_relaunch_and_locktask_overlay`
  - 规避与对抗特征：`only_12_manifest_permissions, rc4_jar_hidden_as_assets_fonts_default_ttf, leaked_aosp_test_key_signing`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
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
- **诚实可解层级 (`solvable_layers`)**：`SG, 3B-Agent` — 含 SG 信号：GT 实测无障碍服务（BIND_ACCESSIBILITY_SERVICE/AccessibilityNodeInfo）、READ_SMS/RECEIVE_SMS 与 SYSTEM_ALERT_WINDOW 的静态组合，且 ui_pwd_hits 命中 password/login/signin/bank/webview 字样，静态门控可触发。
- **落盘二进制精确校验**：`SHA-256 = 80854d5c3571a7952059893135cca2653449607258a61200112158e7b4181b05` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/EventBot__80854d5c35.apk)

**实证复核摘要**：该 2.06MB 单 dex（2.75MB，无壳）APK 的静态字节呈现无障碍节点监听、短信截取、悬浮窗与二阶段安装的权限组合，符合无障碍滥用的金融窃密/投递木马。静态边界：样本来自 Pool03 静态池、未动态跑通，GT 未实测到真实 UI 密码框资源、覆盖层 HTML 或任何 URL，故按严苛口径归为无 UI 密码框的静默窃密子轨，而非移动银行覆盖层钓鱼。

**本地磁盘实测证据锚点**：
- GT 实测 dex_count=1、total_dex_bytes=2752452、packer_hits 为空，APK 非壳化可完整静态解析；a11y_and_perm_hits 命中 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、AccessibilityNodeInfo 及 MediaProjection。
- manifest 实测 16 项权限，含 READ_SMS/RECEIVE_SMS/BROADCAST_SMS、SYSTEM_ALERT_WINDOW、REQUEST_INSTALL_PACKAGES、REQUEST_COMPANION_RUN_IN_BACKGROUND；urls 为空，未见 C2 地址或覆盖层 HTML 资源。

**自查纠偏记录（较旧版报告修正项）**：
- MD 记录 permission_count=12，但 GT 实测 manifest_permissions 为 16 项，权限口径不一致
- MD 所述 RC4 载荷伪装 assets/fonts/default.ttf 与泄露 AOSP 测试密钥签名在 GT 中无对应实测字段，仅见于 MD 描述
<!-- CLAUDE_AUDIT_END -->
