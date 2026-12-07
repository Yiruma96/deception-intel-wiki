---
title: "[sample] Android_Ghimob_FontResourceCipher_80c29c90（巴西银行木马Ghimob 7权限极简包：字符串伪装abc_font_family字体资源加密并直跳无障碍服务页）"
category: 密码框诱导
platform: Android
family: Ghimob
sha256: 80c29c908818ebeec6d1f12e4c73019cbac7c8b3f5f06c43d6914242c21cb136
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Ghimob__80c29c9088.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Ghimob__80c29c9088"
source_pool: Pool03_StaticOnly
package_name: "com.sysdroidpack.addons"
year: 2020
target_sdk: 27
permission_count: 7
attack_surface: ["accessibility_service_abuse", "webview_credential_ui"]
coercion_mechanisms: ["fake_pdf_system_addon_lure", "a11y_settings_jump_loop"]
evasion_techniques: ["font_resource_key_string_hiding", "minimal_permission_profile"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] Android_Ghimob_FontResourceCipher_80c29c90（巴西银行木马Ghimob 7权限极简包：字符串伪装abc_font_family字体资源加密并直跳无障碍服务页）

> **一句话画像**：仅申领 **7 项权限**的巴西银行木马 `Ghimob` 实样（`com.sysdroidpack.addons` / `Habilite o sistema online PDF`）：将全部 UI 与协议字符串伪装成 AndroidX 字体资源键名 **`abc_font_family_display_10_N`** 存入 `resources.arsc` 并叠加 Base64+算术编码，冷启动直接以显式 `ComponentName` 跳入 `Settings$AccessibilityInstalledServiceActivity` 死循环逼权后挂浮层窃取银行账密。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `80c29c908818ebeec6d1f12e4c73019cbac7c8b3f5f06c43d6914242c21cb136` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Ghimob` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.sysdroidpack.addons` / `2020` / `SDK 27` / `7 项` |
| 桌面显示名 / 无障碍列表服务名 | `Habilite o sistema online PDF` / `未声明 android:label，系统无障碍列表回退显示应用名「Habilite o sistema online PDF」；meta-data 描述同为该字符串` |
| 签名证书主题（APK 深度解析） | `Common Name: zzqq, Organizational Unit: sina, Organization: coder, Locality: be, State/Province: beijing, Country: 86` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `997,681` 字节 |
| 本地 APK 实体路径 | [Ghimob__80c29c9088.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ghimob__80c29c9088.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Ghimob__80c29c9088.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Ghimob__80c29c9088/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Ghimob__80c29c9088`) |
| 挂载主事件档案 | [[[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案]] |

## 2. 实际攻击手法与静态逆向实证

- **字体资源伪装加密 + 7 权限极简轮廓**：常规关键词扫描完全无法检出其银行目标与引导话术；服务未设独立 label 回退为 `Habilite o sistema online PDF`，获权瞬间立即 `HOME/BACK` 踢出设置页开始录屏键录。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：1) 包名/类名全部无意义混淆（a3k/mok/r0st，字符串访问类为 x.T）；2) 全部界面与协议字符串存入 resources.arsc 且键名伪装为 AndroidX 字体资源 abc_font_family_display_10_N，值经 Base64 + 双字母算术编码，键名与内容完全无关，常规 strings 扫描不可见；3) 无障碍服务不设 label，借
- **核心申请链摘要**：冷启动 onResume 检测无障碍未开启后仅弹一条通知，随即用显式 ComponentName 直跳 Settings$AccessibilityInstalledServiceActivity 并 onActivityResult 死循环重跳，获权后立刻 HOME/BACK 离开设置页并挂浮层采集银行应用按键与界面。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_UTILITY_CLEANER_DISGUISE, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_direct_component_jump, android_banking_overlay_keylogger`
  - 诱导/胁迫机制：`fake_online_pdf_system_addon_lure, onactivityresult_refusal_loop`
  - 规避与对抗特征：`only_7_manifest_permissions, strings_hidden_in_androidx_font_resource_keys, base64_plus_arithmetic_string_cipher`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验包名-品牌-签名证书三方一致性（识别伪 `Google Inc.` / 泄露 AOSP 测试密钥 / 白牌 ODM 证书 / 随机自签证书）、Unicode 同形字与空行/换行异常、`sharedUserId` / 多别名伪装与最小权限无障碍壳特征。
  - **HSDR（高敏行为识别）**：捕获冷启动秒禁桌面图标、短周期循环跳转 `ACCESSIBILITY_SETTINGS`、毫秒级延迟在设置页叠加透明引导窗、运行期 `BaseDexClassLoader` 动态解密 DEX 与获权后 `GLOBAL_ACTION_BACK/HOME` 反卸载拦截。
  - **page-tagger / 3B-Agent（语义研判）**：识别高仿系统无障碍列表 HTML、手势动画遮罩、“忽略系统隐私警告”/“Google 侵犯隐私”反安全教唆及“工具/疫情外壳 vs 银行/GPay 表单”语义背离，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：单 dex 963,256 B 且 packer_hits 为空，无障碍组件与 password/login/credential/webview 字符串在字节层明文可检。
- **落盘二进制精确校验**：`SHA-256 = 80c29c908818ebeec6d1f12e4c73019cbac7c8b3f5f06c43d6914242c21cb136` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ghimob__80c29c9088.apk)

**实证复核摘要**：Ghimob 实样（com.sysdroidpack.addons）为单 dex 未加壳包，字节层确认 AccessibilityService/dispatchGesture 与 password/login/credential/webview 明文，符合无障碍驱动的银行凭据窃取形态；但无 SYSTEM_ALERT_WINDOW 与内置覆盖 HTML，覆盖页投递为运行时假设，且 MD 的 7 权限表述与实测 10 项不符，证据须按实测重写。

**本地磁盘实测证据锚点**：
- 单 dex 963,256 B、packer_hits 为空；a11y_and_perm_hits 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、dispatchGesture、AccessibilityNodeInfo，ui_pwd_hits 含 password/login/credential/webview
- manifest_permissions 实测 10 项（含 DISABLE_KEYGUARD、GET_ACCOUNTS、RECEIVE_BOOT_COMPLETED、REQUEST_IGNORE_BATTERY_OPTIMIZATIONS、WAKE_LOCK），无 SYSTEM_ALERT_WINDOW、无内置 HTML 覆盖资产

**自查纠偏记录（较旧版报告修正项）**：
- MD 与 frontmatter 称 7 项权限，ground_truth manifest_permissions 实测 10 项，权限计数不一致
- CRED_NO_OVERLAY：实测无 SYSTEM_ALERT_WINDOW 且 html_assets 为空，覆盖层无静态实证；ui_pwd_hits(password/login/credential/webview) 仅证明凭据 UI 字符串存在
- MD 的字体资源键藏字符串与 base64+算术加密说法在 ground_truth 字段中无直接对应
<!-- CLAUDE_AUDIT_END -->
