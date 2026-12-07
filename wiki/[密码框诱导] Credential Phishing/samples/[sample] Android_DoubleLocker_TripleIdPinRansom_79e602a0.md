---
title: "[sample] Android_DoubleLocker_TripleIdPinRansom_79e602a0（DoubleLocker三重伪装无障碍勒索木马：Flash外壳+Google Play services无障碍+默认桌面强改PIN锁机）"
category: 密码框诱导
platform: Android
family: DoubleLocker
sha256: 79e602a062d05fbb1409afc16e6d41ac0645576b2b5c1899dc93e6852c30a71f
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\DoubleLocker__79e602a062.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\DoubleLocker__79e602a062"
source_pool: Pool03_StaticOnly
package_name: "owd.qusutsqfdo.mbpepvxhxly"
year: 2017
target_sdk: 16
permission_count: 19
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
# [sample] Android_DoubleLocker_TripleIdPinRansom_79e602a0（DoubleLocker三重伪装无障碍勒索木马：Flash外壳+Google Play services无障碍+默认桌面强改PIN锁机）

> **一句话画像**：由银行木马代码基演化的无障碍勒索代表 `DoubleLocker` 实样（19 权限）：在单一 APK 内构造**三套完全割裂的身份**——桌面名 `Adobe Flash Player`、无障碍服务名 `Google Play services`、HOME 入口名 `Android default launcher`；借 100ms 半透明悬浮窗逼开无障碍后自动点确设备管理员权限、屏蔽返回键并篡改设备锁屏 PIN 勒索。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `79e602a062d05fbb1409afc16e6d41ac0645576b2b5c1899dc93e6852c30a71f` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `DoubleLocker` |
| 包名 / 年份 / `targetSdk` / 权限数 | `owd.qusutsqfdo.mbpepvxhxly` / `2017` / `SDK 16` / `19 项` |
| 桌面显示名 / 无障碍列表服务名 | `Adobe Flash Player` / `Google Play services` |
| 签名证书主题（APK 深度解析） | `Common Name: Putwk Wmonsckt, Organizational Unit: Zdagtbdix, Organization: Cpvmqb, Locality: Iepmcs, State/Province: Tppqwgfcw, Country: US` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `368,272` 字节 |
| 本地 APK 实体路径 | [DoubleLocker__79e602a062.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/DoubleLocker__79e602a062.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\DoubleLocker__79e602a062.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/DoubleLocker__79e602a062/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\DoubleLocker__79e602a062`) |
| 挂载主事件档案 | [[[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **三方身份极端错配教科书实样**：Launcher、AccessibilityService、HOME Activity 分别冒充 Adobe、Google 与系统默认桌面，`SG` 多入口身份一致性校验与 `HSDR` 100ms 悬浮窗循环均可第一时间拦截。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：三套互不一致的身份（Flash 播放器、Google Play 服务、默认桌面）；双入口伪装——LAUNCHER 类别 Activity 用 @string/app_name，另有 HOME 类别 Activity 用 @string/launcher_desc="Android default launcher" 且 excludeFromRecents+Fullscre
- **核心申请链摘要**：以 Adobe Flash Player 为外壳、把无障碍服务伪装成 Google Play services，冷启动静默装服务后用半透明悬浮窗+100ms 定时器反复催促用户开启无障碍，开启后由服务自行模拟点击系统授权/卸载弹窗并屏蔽返回键，获权后改锁屏密码实现勒索。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_UPDATE_OR_INSTALL, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_MULTI_ALIAS_CAMOUFLAGE`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_self_grant_ransomware, android_lockscreen_pin_hijack`
  - 诱导/胁迫机制：`fake_adobe_flash_and_google_play_services_triple_spoof, 100ms_overlay_nag_loop`
  - 规避与对抗特征：`triple_divergent_identities_flash_gms_launcher, automated_dialog_clicking_and_back_blocking`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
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
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 284,928 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 79e602a062d05fbb1409afc16e6d41ac0645576b2b5c1899dc93e6852c30a71f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/DoubleLocker__79e602a062.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 284,928 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 284,928 字节），packer_hits 为空，AndroidManifest 声明 21 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
