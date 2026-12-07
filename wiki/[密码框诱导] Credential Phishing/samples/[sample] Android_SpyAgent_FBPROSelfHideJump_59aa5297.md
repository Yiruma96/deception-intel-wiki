---
title: "[sample] Android_SpyAgent_FBPROSelfHideJump_59aa5297（SpyAgent/FBPRO零话术L0直跳木马：跳无障碍设置前先自毁桌面图标并全量回传应用文本至ddns.net）"
category: 密码框诱导
platform: Android
family: SpyAgent
sha256: 59aa5297b983f2709a113eab96d1b1e18aa04029b1089ba0b3f23ed68f6659ab
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SpyAgent__59aa5297b9.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyAgent__59aa5297b9"
source_pool: Pool02_UTG_NoA11y
package_name: "yps.eton.application"
year: 2018
target_sdk: 22
permission_count: 32
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_SpyAgent_FBPROSelfHideJump_59aa5297（SpyAgent/FBPRO零话术L0直跳木马：跳无障碍设置前先自毁桌面图标并全量回传应用文本至ddns.net）

> **一句话画像**：仿冒 `FBPRO`（Facebook Pro）的窃密木马 `SpyAgent` 实样（`yps.eton.application`，签名证书暴露中东构建信息 `OU=sector2, L=diwanea, C=iq`）：冷启动在**跳转 `ACCESSIBILITY_SETTINGS` 之前先将自身 LAUNCHER 图标置为 `DISABLED`** 使受害者无法返回核验，全程零说明文本与取消入口，获权后全量捕获各金融/社交界面输入文本回传 `ddns[.]net`。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `59aa5297b983f2709a113eab96d1b1e18aa04029b1089ba0b3f23ed68f6659ab` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `SpyAgent` |
| 包名 / 年份 / `targetSdk` / 权限数 | `yps.eton.application` / `2018` / `SDK 22` / `32 项` |
| 桌面显示名 / 无障碍列表服务名 | `FBPRO` / `FBPRO（@string/service_name，与桌面名同名，系统无障碍列表中无功能说明）` |
| 签名证书主题（APK 深度解析） | `Email Address: arshad.alkaabi96@gmail.com, Common Name: arshad ali, Organizational Unit: sector2, Organization: non, Locality: diwanea, State/Province: non, Cou` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `860,388` 字节 |
| 本地 APK 实体路径 | [SpyAgent__59aa5297b9.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyAgent__59aa5297b9.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyAgent__59aa5297b9.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyAgent__59aa5297b9/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyAgent__59aa5297b9`) |
| 挂载主事件档案 | [[[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **先毁图标再跳转的 L0 反核验模式**：无障碍服务不声明 `android:description`，伴生 Activity `h` 设 `android:label=""`，属于典型 `L0 裸跳零话术` 样本，主要依靠 `HSDR` 行为时序（禁图标→直跳无障碍设置）与 `SG` 截断。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务未声明 android:description（系统开启警告页无任何用途说明）；跳转前用 setComponentEnabledSetting 将自身 LAUNCHER 组件置为 DISABLED 使桌面图标消失、用户无法返回应用详情核对；伴生 Activity h 设 android:label="" + @drawable/transparent 透明图标 +
- **核心申请链摘要**：冷启动即以开关字符串控制、先自禁 LAUNCHER 图标再静默跳转 android.settings.ACCESSIBILITY_SETTINGS，全程零说明文案、零取消入口，获权后全量事件记录各应用界面文本外发 ddns.net 控制端。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_SYSTEM_A11Y_DESCRIPTION, COERCE_NO_SKIP_NON_CANCELABLE, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH, DROPPER_STAGE1_INSTALL_OR_EMBEDDED`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_l0_bare_accessibility_jump, android_keystroke_window_text_harvester`
  - 诱导/胁迫机制：`zero_rationale_direct_a11y_settings_jump`
  - 规避与对抗特征：`disable_launcher_icon_before_settings_jump, blank_label_companion_activity, iraqi_attacker_cert_ddns_c2`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验包名-品牌-签名证书三方一致性（识别伪 `Google Inc.` / 泄露 AOSP 测试密钥 / 白牌 ODM 证书 / 随机自签证书）、Unicode 同形字与空行/换行异常、`sharedUserId` / 多别名伪装与最小权限无障碍壳特征。
  - **HSDR（高敏行为识别）**：捕获冷启动秒禁桌面图标、短周期循环跳转 `ACCESSIBILITY_SETTINGS`、毫秒级延迟在设置页叠加透明引导窗、运行期 `BaseDexClassLoader` 动态解密 DEX 与获权后 `GLOBAL_ACTION_BACK/HOME` 反卸载拦截。
  - **page-tagger / 3B-Agent（语义研判）**：识别高仿系统无障碍列表 HTML、手势动画遮罩、“忽略系统隐私警告”/“Google 侵犯隐私”反安全教唆及“工具/疫情外壳 vs 银行/GPay 表单”语义背离，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 651,600 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 59aa5297b983f2709a113eab96d1b1e18aa04029b1089ba0b3f23ed68f6659ab` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyAgent__59aa5297b9.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 651,600 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 651,600 字节），packer_hits 为空，AndroidManifest 声明 33 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
