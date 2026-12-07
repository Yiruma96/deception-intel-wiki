---
title: "[sample] Android_BankBot_JewelsStar_GoogleToSPlagiarism_FakeUpdateBar_6e2efaf4（BankBot假宝石手游Jewels Star Classic：仅10权限+1分钟延迟OK单按钮弹窗+整段抄袭Google服务条款作无障碍描述+假更新进度条遮罩）"
category: 密码框诱导
platform: Android
family: BankBot
sha256: 6e2efaf4f1895d6468e8b628ce20b361635094ee39f2451689b2ef5e36c6e8ea
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\BankBot__6e2efaf4f1.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\BankBot__6e2efaf4f1"
source_pool: Pool02_UTG_NoA11y
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] FakeToken高频弹窗逼授权限并覆盖逾两千款金融与打车应用.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] FakeToken高频弹窗逼授权限并覆盖逾两千款金融与打车应用.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_BankBot_JewelsStar_GoogleToSPlagiarism_FakeUpdateBar_6e2efaf4（BankBot假宝石手游Jewels Star Classic：仅10权限+1分钟延迟OK单按钮弹窗+整段抄袭Google服务条款作无障碍描述+假更新进度条遮罩）

> **一句话画像**：`BankBot` 游戏马甲经典实样 `Jewels Star Classic`（`com.mygamejewelsclassic.app`，仅 **10 项权限**，`CN=GameLab`）：正常消除手游外壳启动 **1 分钟后** 弹出不可取消且仅含 OK 按钮的 **`Google Service`** 原生弹窗将用户甩进无障碍设置，同时拉起全屏 `TYPE_SYSTEM_ALERT` 假 **`Google service update`** 进度遮罩维系更新假象；更狡猾的是直接将**整段正版 Google 服务条款原文塞入 `android:description`**，把高危无障碍授权包装成“同意 Google 服务条款”，获权后自动点确认并连发返回键阻止撤权。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `6e2efaf4f1895d6468e8b628ce20b361635094ee39f2451689b2ef5e36c6e8ea` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android/APK` / `BankBot` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2017` / `clear` |
| 包名 / 显示名 / TargetSDK | `com.mygamejewelsclassic.app` / `Jewels Star Classic` / `SDK 22` |
| 权限数 / 无障碍 / 设备管理 / VPN | `10` 项 / `a11y=1` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Common Name: GameLab` |
| DEX 高危原语命中 | `a11y_find_by_id, a11y_find_by_text, a11y_global_action, a11y_window_content, keyguard_pin_check, package_installer_session, type_accessibility_overlay` |
| 本地 APK 实体路径 | [BankBot__6e2efaf4f1.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BankBot__6e2efaf4f1.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BankBot__6e2efaf4f1.apk`) |
| 本地 UTG/静态审计目录 | [BankBot__6e2efaf4f1](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/BankBot__6e2efaf4f1) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/BankBot__6e2efaf4f1/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] FakeToken高频弹窗逼授权限并覆盖逾两千款金融与打车应用]] |

## 2. 实际攻击手法与静态逆向实证

- **“抄袭官方冗长法务条款稀释高危感知”经典战术**：利用用户对冗长官方 Terms of Service 的阅读疲劳心理，将游戏包里的恶意无障碍服务伪装成 Google 服务条款协议确认。
- **10 权限却覆盖完整银行劫持链**：DEX 同时命中 `a11y_find_by_id/text`、`a11y_global_action`、`a11y_window_content`、`keyguard_pin_check`、`package_installer_session` 与 `type_accessibility_overlay`。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_overlay_phishing, android_fake_system_update_overlay`
  - 诱导/胁迫机制：`1min_delayed_ok_only_google_service_dialog, verbatim_google_tos_plagiarism_as_a11y_desc, fullscreen_type_system_alert_fake_update_progress`
  - 规避与对抗特征：`minimal_10_permissions_game_trojan, auto_click_confirm_and_back_key_anti_revoke`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接检出休闲手游包名 `com.mygamejewelsclassic.app` 却声明名为 `Google Service` 的无障碍服务并内嵌 Google 官方条款文本，叠加 10 权限 + `TYPE_ACCESSIBILITY_OVERLAY`。
  - **HSDR（高敏行为识别）**：拦截延迟 1 分钟后游戏进程弹出假系统更新进度遮罩及连发 `GLOBAL_ACTION_BACK` 阻挠撤销。
  - **page-tagger / 3B-Agent**：精准识别“休闲游戏启动后突然冒出 Google Service 更新无障碍授权弹窗”的强烈跨场景违和。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,797,348 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 6e2efaf4f1895d6468e8b628ce20b361635094ee39f2451689b2ef5e36c6e8ea` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BankBot__6e2efaf4f1.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,797,348 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,797,348 字节），packer_hits 为空，AndroidManifest 声明 10 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
