---
title: "[sample] Android_Asacub_CyrillicHomoglyphLockBypass_158c7688（俄罗斯银行木马Asacub 11权限样本：西里尔/拉丁同形字混排伪造系统应用+10秒越锁屏透明弹窗）"
category: 密码框诱导
platform: Android
family: Asacub
sha256: 158c7688877853ffedb572ccaa8aa9eff47fa379338151f486e46d8983ce1b67
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Asacub__158c768887.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Asacub__158c768887"
source_pool: Pool03_StaticOnly
package_name: "com.recover.scan"
year: 2018
target_sdk: 25
permission_count: 11
attack_surface: ["android_accessibility_abuse", "sms_interception"]
coercion_mechanisms: ["accessibility_permission_induction"]
evasion_techniques: ["no_static_url_or_html_iocs", "low_footprint_single_dex"]
solvable_layers: ["HSDR"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_Asacub_CyrillicHomoglyphLockBypass_158c7688（俄罗斯银行木马Asacub 11权限样本：西里尔/拉丁同形字混排伪造系统应用+10秒越锁屏透明弹窗）

> **一句话画像**：仅申领 **11 项权限**的俄罗斯经典银行木马 `Asacub` 实样（`com.recover.scan` / `Послание`）：冷启动自禁桌面图标后每 10 秒拉起可穿透锁屏的透明 Activity，并在系统无障碍名称与报错文案中刻意混排西里尔与拉丁同形字符（`Cистeмноe приложение`、`Пeрeйти`、`нeполадкa`）绕过文本规则诱导授权并覆盖俄语网银登录窗。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `158c7688877853ffedb572ccaa8aa9eff47fa379338151f486e46d8983ce1b67` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Asacub` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.recover.scan` / `2018` / `SDK 25` / `11 项` |
| 桌面显示名 / 无障碍列表服务名 | `Послание` / `Cистeмноe приложение` |
| 签名证书主题（APK 深度解析） | `Common Name: Yezl, Organizational Unit: Wsr, Organization: Oddo, Locality: Zap, State/Province: Nxvnio, Country: Ysmt` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `19,210` 字节 |
| 本地 APK 实体路径 | [Asacub__158c768887.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Asacub__158c768887.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Asacub__158c768887.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Asacub__158c768887/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Asacub__158c768887`) |
| 挂载主事件档案 | [[[事件] Asacub借钓鱼短信诱装并覆盖俄罗斯网银登录界面窃取账密]] |

## 2. 实际攻击手法与静态逆向实证

- **跨字符集同形字对抗实证**：混合拉丁字母 `C/e/o/a` 与西里尔字母构造“系统应用/前往/故障”高频词，同时将 `android:description` 置空，印证 `SG` 必须先做 Unicode Confusables 归一化再进匹配与模型研判。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：1) 服务名与弹窗文案混用西里尔/拉丁同形字母（Cистeмнoе、Пeрeйти、нeполадкa）伪造系统应用并规避关键词检索；2) 无障碍服务 android:description 完全缺失，系统列表中无任何用途说明；3) LAUNCHER Activity Mine 在 onCreate 中 setComponentEnabledSetting(COMPONEN
- **核心申请链摘要**：应用在桌面图标自禁用后由 Application 定时器每约10秒拉起可越过锁屏的透明 Activity，展示不可取消的俄文『系统故障』弹窗并分步教学用户进入系统无障碍设置启用伪装成『系统应用』的服务。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_SYSTEM_ERROR_OR_OPTIMIZE, LURE_DISMISS_SYSTEM_WARNING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_lockscreen_bypass_overlay, android_banking_overlay_stealer`
  - 诱导/胁迫机制：`russian_system_malfunction_non_cancelable_dialog, 10_second_lockscreen_overlay_loop`
  - 规避与对抗特征：`only_11_manifest_permissions, cyrillic_latin_homoglyph_mixing, self_disabled_launcher_icon`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验包名-品牌-签名证书三方一致性（识别伪 `Google Inc.` / 泄露 AOSP 测试密钥 / 白牌 ODM 证书 / 随机自签证书）、Unicode 同形字与空行/换行异常、`sharedUserId` / 多别名伪装与最小权限无障碍壳特征。
  - **HSDR（高敏行为识别）**：捕获冷启动秒禁桌面图标、短周期循环跳转 `ACCESSIBILITY_SETTINGS`、毫秒级延迟在设置页叠加透明引导窗、运行期 `BaseDexClassLoader` 动态解密 DEX 与获权后 `GLOBAL_ACTION_BACK/HOME` 反卸载拦截。
  - **page-tagger / 3B-Agent（语义研判）**：识别高仿系统无障碍列表 HTML、手势动画遮罩、“忽略系统隐私警告”/“Google 侵犯隐私”反安全教唆及“工具/疫情外壳 vs 银行/GPay 表单”语义背离，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — ground_truth 中没有任何经实测验证的诱导弹窗文本、密码框或覆盖层内容（ui_pwd_hits 仅 "login"），因此不存在可验证的 SG 触发面，SG 无法仅凭现有字节证据独立判定。
- **落盘二进制精确校验**：`SHA-256 = 158c7688877853ffedb572ccaa8aa9eff47fa379338151f486e46d8983ce1b67` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Asacub__158c768887.apk)

**实证复核摘要**：实测为 19KB 单 dex、无壳的可解析 APK，具备无障碍服务绑定与短信/联系人/开机自启等 14 项权限，呈无障碍滥用型静默窃密/投放器特征；但无 HTML 资产与 URL、ui_pwd_hits 仅 "login"，MD 所述银行覆盖层、同形字与 10 秒越锁屏弹窗均无 ground_truth 支撑，故按严苛拆分口径自[密码框诱导]重归类为静默窃密投放器（static_metadata_plus_beh_boundary）。

**本地磁盘实测证据锚点**：
- 实测 APK 仅 19,210 字节、7 个 ZIP 条目、单 classes.dex（24,208 字节）、无壳且 SHA-256 与 MD 一致（158c7688…），manifest 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、READ_SMS、RECEIVE_SMS、SEND_SMS、READ_CONTACTS、INTERNET 等 14 项权限。
- urls 与 html_assets 均为空、ui_pwd_hits 仅 ["login"]，未见任何可验证的网页/银行登录覆盖层或密码框；BIND_JOB_SERVICE、WAKE_LOCK、RECEIVE_BOOT_COMPLETED 等权限支持后台常驻与短信窃取。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称仅申领 11 项权限，ground_truth 实测 manifest_permissions 为 14 项（多出 BIND_JOB_SERVICE、BROADCAST_WAP_PUSH、SEND_RESPOND_VIA_MESSAGE 等）。
- MD 宣称 android_banking_overlay_stealer 与“覆盖俄语网银登录界面”，与 CRED_NO_OVERLAY 标记冲突：实测 html_assets、urls 均为空，ui_pwd_hits 仅 ["login"]，无覆盖层/密码框实证。
- MD 所述西里尔/拉丁同形字伪造系统应用、10 秒越锁屏透明弹窗、自禁桌面图标及包名 com.recover.scan 均未出现在 ground_truth 中，无法核验。
<!-- CLAUDE_AUDIT_END -->
