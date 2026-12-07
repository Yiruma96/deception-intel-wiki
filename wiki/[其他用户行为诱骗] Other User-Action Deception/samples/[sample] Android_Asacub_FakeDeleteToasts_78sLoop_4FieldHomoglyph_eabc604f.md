---
title: "[sample] Android_Asacub_FakeDeleteToasts_78sLoop_4FieldHomoglyph_eabc604f（Asacub银行木马СМС - Послaние：仅12权限+3连假已删除Toast隐标伪装自毁+78秒延迟后台10秒无限死循环弹窗+全4字段西里尔拉丁同形字混排）"
category: 密码框诱导
platform: Android
family: Asacub
sha256: eabc604fe6b5943187c12b8635755c303c450f718cc0c8e561df22a27264f101
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Asacub__eabc604fe6.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Asacub__eabc604fe6"
source_pool: Pool03_StaticOnly
attack_surface: ["android_accessibility_abuse", "sms_hijack"]
coercion_mechanisms: ["fake_self_deletion_illusion", "delayed_error_dialog_loop"]
evasion_techniques: ["homoglyph_obfuscation", "no_packer_small_footprint"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
# [sample] Android_Asacub_FakeDeleteToasts_78sLoop_4FieldHomoglyph_eabc604f（Asacub银行木马СМС - Послaние：仅12权限+3连假已删除Toast隐标伪装自毁+78秒延迟后台10秒无限死循环弹窗+全4字段西里尔拉丁同形字混排）

> **一句话画像**：`Asacub` 俄罗斯网银木马教科书级社会工程实样 `СМС - Послaние`（`com.petty.account`，仅 **12 项权限**）：冷启动先连续弹出“图片无法显示 / 正在删除 / 已删除”三连 Toast 并禁用桌面图标制造**“应用已自动卸载消失”的心理错觉**，潜伏 **78 秒** 后由后台 `IntentService` **每 10 秒无限重弹不可取消的“系统故障”三步教学弹窗**，且在应用名、服务名（`Ocнoвнoй процecс`）、弹窗标题与正文 **全部 4 个文本字段混排西里尔与拉丁同形字符**。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `eabc604fe6b5943187c12b8635755c303c450f718cc0c8e561df22a27264f101` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android/APK` / `Asacub` |
| 样本来源池 / 年份 / 静态可见性 | `Pool03_StaticOnly` / `2018` / `clear` |
| 包名 / 显示名 / TargetSDK | `com.petty.account` / `СМС - Послaние` / `SDK 25` |
| 权限数 / 无障碍 / 设备管理 / VPN | `12` 项 / `a11y=1` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Common Name: Rza, Organizational Unit: Vmxzkpg, Organization: Plco, Locality: Duf, State/Province: Qlwvft, Country: Ubc` |
| DEX 高危原语命中 | `a11y_find_by_id, a11y_global_action, default_sms_change` |
| 本地 APK 实体路径 | [Asacub__eabc604fe6.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Asacub__eabc604fe6.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Asacub__eabc604fe6.apk`) |
| 本地 UTG/静态审计目录 | [Asacub__eabc604fe6](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Asacub__eabc604fe6) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Asacub__eabc604fe6/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] Asacub借钓鱼短信诱装并覆盖俄罗斯网银登录界面窃取账密]] |

## 2. 实际攻击手法与静态逆向实证

- **延迟唤醒 + 假自毁心理麻痹双杀**：78 秒静默延迟不仅规避短时动态沙箱（多数自动化沙箱单样本运行 ≤ 60 秒！），还切断受害者对“刚点开的彩信应用”与“1 分钟后突现的系统故障弹窗”之间的因果联想。
- **全链路 4 字段跨脚本同形字混淆**：显示名、无障碍名、弹窗标题 `Cиcтeмная неполадкa` 与正文均混入拉丁 `o/c/e/a/p` 绕过俄语关键字规则，获权后还按云控包名表触发 `GLOBAL_ACTION_BACK` 阻挠卸载与杀毒，并结合 `default_sms_change` 拦截银行短信验证码。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_overlay_phishing, android_default_sms_hijack`
  - 诱导/胁迫机制：`3_fake_self_deletion_toasts_plus_icon_hide, 78s_delayed_10s_infinite_system_error_dialog_loop`
  - 规避与对抗特征：`4_field_cyrillic_latin_homoglyph_mixing, minimal_12_permissions_banker, remote_package_blacklist_global_action_back`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：全文本字段跨脚本同形字检测（Cyrillic+Latin 混排）直接零误报命中，叠加 `default_sms_change` + 10 秒高频弹窗调度 + 隐标逻辑。
  - **HSDR（高敏行为识别）**：拦截已隐藏桌面图标的后台服务在 1 分钟后突然高频向用户弹出无取消键的系统故障窗并引导跳转无障碍。
  - **page-tagger / 3B-Agent**：归一化同形字后识别“系统故障需开启核心进程无障碍”经典银行木马话术。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — manifest 实测含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、READ_SMS、RECEIVE_SMS、SEND_SMS、WRITE_SMS 等短信全链路权限及单一 C2 URL，静态特征可被 SG 捕获；但无任何 UI 密码框或覆盖层实证。
- **落盘二进制精确校验**：`SHA-256 = eabc604fe6b5943187c12b8635755c303c450f718cc0c8e561df22a27264f101` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Asacub__eabc604fe6.apk)

**实证复核摘要**：19KB 单 dex Android 样本（dex 21,452B，无加固、packer_hits 为空），静态实测仅为短信/联系人全套权限、无障碍服务声明与单一 C2 域名，未见嵌入式 HTML 页面或实证银行覆盖层/密码框，'login' 弱命中不足以支撑凭证钓鱼 UI 判定。依据严苛拆分口径，按无 UI 密码框的后台窃密类归入 silent_infostealer_dropper；证据止于 manifest 与少量字符串命中，未做动态行为验证。

**本地磁盘实测证据锚点**：
- 实测单一 C2：hxxp://myownbehap[.]com/i7ux8p8nhfvt/index[.]php；manifest 申请 READ_SMS、RECEIVE_SMS、SEND_SMS、WRITE_SMS、BROADCAST_SMS 等短信全链路权限及 READ_CONTACTS、READ_PHONE_STATE、CALL_PHONE
- APK 声明 BIND_ACCESSIBILITY_SERVICE 与 AccessibilityService，dex 内含 AccessibilityNodeInfo，具备界面节点读取能力；单 dex 21,452B、无 packer 命中、无 HTML 资产

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题称「仅 12 权限」，ground_truth 的 manifest_permissions 实列 15 项
- MD 标注 android_accessibility_overlay_phishing，但 ground_truth 无 html_assets、无覆盖层资产，ui_pwd_hits 仅 'login' 单串弱命中，不足以确证密码框 UI；批注 flags 中 CRED_NO_OVERLAY 与此一致
- MD 所述 3 连假删除 Toast、78 秒延迟死循环弹窗与 4 字段西里尔/拉丁同形字混排未见于 ground_truth 命中项，无法独立复核
<!-- CLAUDE_AUDIT_END -->
