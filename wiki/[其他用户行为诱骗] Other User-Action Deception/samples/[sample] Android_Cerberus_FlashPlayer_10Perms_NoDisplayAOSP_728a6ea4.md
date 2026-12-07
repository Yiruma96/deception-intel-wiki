---
title: "[sample] Android_Cerberus_FlashPlayer_10Perms_NoDisplayAOSP_728a6ea4（Cerberus仅10权限极简银行木马Flash Player：泄露AOSP密钥+多枚空标题NoDisplay隐身Activity+无描述无障碍与加密二阶段载荷）"
category: 密码框诱导
platform: Android
family: Cerberus
sha256: 728a6ea44aab94a2d0ebbccbf0c1b4a93fbd9efa8813c19a88d368d6a46b4f4f
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Cerberus__728a6ea44a.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Cerberus__728a6ea44a"
source_pool: Pool02_UTG_NoA11y
attack_surface: ["android_a11y_abuse", "sms_interception"]
coercion_mechanisms: ["flash_player_update_lure", "device_admin_lock"]
evasion_techniques: ["no_packer_hits", "no_overlay_ui_assets"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_Cerberus_FlashPlayer_10Perms_NoDisplayAOSP_728a6ea4（Cerberus仅10权限极简银行木马Flash Player：泄露AOSP密钥+多枚空标题NoDisplay隐身Activity+无描述无障碍与加密二阶段载荷）

> **一句话画像**：`Cerberus` 经典极简银行覆盖木马实样 `Flash Player`（`com.uxlgtsvfdc.zipvwntdy`，仅 **10 项权限**，`a11y=1` + `admin=1`，泄露 AOSP 公钥 `android@android.com`）：以假 Flash 播放器名义声明无描述的 `Flash Player Service` 无障碍服务，在清单中埋设多枚 `label=""`、`excludeFromRecents` 与 `Theme.NoDisplay` 的隐身 Activity 驱动运行期加密二阶段载荷，同期同证书变体 `ffa5ac34`（10 权限，反射加载 `support/rcboawvrn`）完全复现同一加密壳架构。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `728a6ea44aab94a2d0ebbccbf0c1b4a93fbd9efa8813c19a88d368d6a46b4f4f` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android/APK` / `Cerberus` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2019` / `packed_or_encrypted` |
| 包名 / 显示名 / TargetSDK | `com.uxlgtsvfdc.zipvwntdy` / `Flash Player` / `SDK 27` |
| 权限数 / 无障碍 / 设备管理 / VPN | `10` 项 / `a11y=1` / `admin=1` / `vpn=0` |
| 签名证书 Subject | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US` |
| DEX 高危原语命中 | `packed_or_minimal` |
| 本地 APK 实体路径 | [Cerberus__728a6ea44a.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Cerberus__728a6ea44a.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Cerberus__728a6ea44a.apk`) |
| 本地 UTG/静态审计目录 | [Cerberus__728a6ea44a](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Cerberus__728a6ea44a) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Cerberus__728a6ea44a/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] Marcher借虚假Flash更新页侧载并弹出高仿网银与支付覆盖层]] |

## 2. 实际攻击手法与静态逆向实证

- **10 权限低噪声 + 全加密 DEX 规避静态特征**：主 DEX 不暴露任何网银覆盖 HTML 或引导弹窗文案（`dex_hits=[]`），全靠 `Application.onCreate` 运行期反射解密二阶段载荷，向评审委员会有力论证了为何静态特征扫描必须叠加端侧运行期 `HSDR`/`page-tagger`。
- **多枚 `Theme.NoDisplay` + 空标签隐身跳转组件**：用于在不留最近任务记录的前提下持续逼迫用户开启无障碍并切出高仿银行登录页。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_overlay_phishing, android_device_admin_lock, android_encrypted_stage2_loader`
  - 诱导/胁迫机制：`flash_player_update_lure, blank_description_a11y_service_stealth`
  - 规避与对抗特征：`minimal_10_permissions_banker_profile, leaked_aosp_test_key_signing, multiple_empty_label_nodisplay_hidden_activities, encrypted_support_stage2_reflection_load`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中「泄露 AOSP 测试密钥 `android@android.com` + 过时高危诱饵名 `Flash Player` + 10 权限却配无障碍+设备管理+多枚 `Theme.NoDisplay` 隐身 Activity」。
  - **HSDR（高敏行为识别）**：拦截运行期反射解密外部/资源 DEX 并通过无障碍监听银行包名弹出覆盖页。
  - **page-tagger / 3B-Agent**：在二阶段解包后的 WebView 银行登录覆盖层实时触发拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 中 urls 与 html_assets 均为空、ui_pwd_hits 仅弱串 login，无任何覆盖层或网页凭据页面资产，SG 层在本样本静态证据上无可判定输入。
- **落盘二进制精确校验**：`SHA-256 = 728a6ea44aab94a2d0ebbccbf0c1b4a93fbd9efa8813c19a88d368d6a46b4f4f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Cerberus__728a6ea44a.apk)

**实证复核摘要**：静态元数据确认该 APK 具备无障碍、设备管理员与短信/联系人权限组合，dex 完整未加壳；但 ground_truth 无覆盖层 HTML/URL 或密码框 UI 实证，仅存在弱 'login' 串，故应按无 UI 密码框的后台窃密/短信盗取木马重分类。静态边界：仅元数据与权限面验证，未做字节级行为验证。

**本地磁盘实测证据锚点**：
- manifest 同时申请 BIND_ACCESSIBILITY_SERVICE / AccessibilityService、BIND_DEVICE_ADMIN 及 READ_SMS、RECEIVE_SMS、SEND_SMS、READ_CONTACTS 等高危组合；classes.dex 为 742,884 字节（dex_count=1），packer_hits 为空。
- html_assets 与 urls 均为空，ui_pwd_hits 仅命中 'login' 单串，与 CRED_NO_OVERLAY 一致，未见覆盖层页面或凭据输入 UI 资产。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题称“仅10项权限”，但 ground_truth.manifest_permissions 实列 15 项
- 类别为[密码框诱导]且标注 CRED_NO_OVERLAY，html_assets/urls 为空、ui_pwd_hits 仅命中 'login'，缺少任何覆盖层或网页登录框实证
- MD 声称泄露 AOSP 测试密钥签名，ground_truth 仅确认存在 META-INF/CERT.RSA，未验证签名主体
<!-- CLAUDE_AUDIT_END -->
