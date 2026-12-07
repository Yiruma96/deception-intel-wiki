---
title: "[sample] Android_Cerberus_2023Turkish1WordDelta_5362c410（2023 Cerberus土耳其假系统更新：应用名与服务名一词微差规避同名检测+大量空标题Theme.NoDisplay）"
category: 密码框诱导
platform: Android
family: Cerberus
sha256: 5362c4101f153eedaca5344cdec4897af155b364dd1609ad19a495af745fcc50
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Cerberus__5362c4101f.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Cerberus__5362c4101f"
source_pool: Pool03_StaticOnly
package_name: "foztfoooubzwjwkapdthkpmw.zifgisscqs.gylqexbgzbysbeituofejtazcwh"
year: 2023
target_sdk: 29
permission_count: 20
attack_surface: ["android_banking_trojan", "sms_interception"]
coercion_mechanisms: ["fake_system_update_lure", "accessibility_enablement_lure"]
evasion_techniques: ["one_word_delta_app_vs_service_label", "empty_labels_and_theme_nodisplay"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_Cerberus_2023Turkish1WordDelta_5362c410（2023 Cerberus土耳其假系统更新：应用名与服务名一词微差规避同名检测+大量空标题Theme.NoDisplay）

> **一句话画像**：2023 年面向土耳其用户的 20 权限 `Cerberus` 加壳实样（随机 64 字符超长包名，AOSP 密钥）：刻意将桌面名设为 `Player Sistem Güncelleme` 而将无障碍服务名微调一词为 `Player Güncellemesi` 规避“完全同名”规则，并把大量 Activity 设为 `android:label=""` 与 `Theme.NoDisplay` 掩护二阶段加密银行木马。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `5362c4101f153eedaca5344cdec4897af155b364dd1609ad19a495af745fcc50` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Cerberus` |
| 包名 / 年份 / `targetSdk` / 权限数 | `foztfoooubzwjwkapdthkpmw.zifgisscqs.gylqexbgzbysbeituofejtazcwh` / `2023` / `SDK 29` / `20 项` |
| 桌面显示名 / 无障碍列表服务名 | `Player Sistem Güncelleme` / `Player Güncellemesi` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `packed_or_encrypted` |
| 体积 | `1,716,416` 字节 |
| 本地 APK 实体路径 | [Cerberus__5362c4101f.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Cerberus__5362c4101f.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Cerberus__5362c4101f.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Cerberus__5362c4101f/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Cerberus__5362c4101f`) |
| 挂载主事件档案 | [[[事件] 土耳其仿冒HGS高速过路费欠费短信高仿政务网页盗刷银行卡]] |

## 2. 实际攻击手法与静态逆向实证

- **一词微差 + 无界面主题（`Theme.NoDisplay`）反规则设计**：揭示静态规则不可只写精确字符串相等判断，需引入编辑距离与语义相似度。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：1) 桌面名与无障碍服务名仅差一个词（Sistem Güncelleme vs Güncellemesi），规避同名/同串检测；2) 无障碍服务完全不声明 android:description，系统列表中无任何用途说明；3) 大量 Activity 使用 android:label="" 与 Theme.NoDisplay / Translucent.NoTitleBar
- **核心申请链摘要**：伪装成土耳其语“Player 系统更新”的 Cerberus 系银行木马，冷启动即由 Application 解密加载二阶段 dex，再以无 description、仅显示为“Player Güncellemesi”的静默无障碍服务诱导用户开启全局读屏权限，全部引导文案藏在加密载荷内。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, LURE_FAKE_UPDATE_OR_INSTALL, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH, DROPPER_STAGE1_INSTALL_OR_EMBEDDED, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_packed_turkish_update_banker`
  - 诱导/胁迫机制：`fake_turkish_player_system_update_lure`
  - 规避与对抗特征：`one_word_delta_app_vs_service_label, theme_nodisplay_and_empty_activity_labels, leaked_aosp_test_key_20_perms`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 包内存在 WebView、password、login、signin、credential 等可被 SG 判读的敏感字符串与假系统更新诱饵语境，但无真实登录框页面，SG 仅作辅助文本信号。
- **落盘二进制精确校验**：`SHA-256 = 5362c4101f153eedaca5344cdec4897af155b364dd1609ad19a495af745fcc50` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Cerberus__5362c4101f.apk)

**实证复核摘要**：该 APK 实测声明无障碍服务、设备管理器与短信读写权限，但包内无任何真实密码框或银行覆盖层资源，符合无 UI 的后台窃密投递器特征；受截断实测字段限制，仅能核验元数据与权限面，载荷行为不可深验，故按严苛口径改判静默窃密子轨。

**本地磁盘实测证据锚点**：
- 能力实测：a11y_and_perm_hits 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService 及 BIND_DEVICE_ADMIN，并声明 READ_SMS、RECEIVE_SMS、SEND_SMS、READ_CONTACTS，具备无障碍滥用与短信、联系人窃取面。
- 结构实测：APK 共 76 条目、仅 1 个 classes.dex、无 so 文件、packer_hits 为空；assets 下 HTML/JS 均为广告渲染模板（apn_omsdk.js、apn_vastvideo.html 等），未见钓鱼登录页或覆盖层表单。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称其为“加壳实样”，但 ground_truth 显示 packer_hits 为空、仅 1 个 classes.dex、无 so 文件，加壳与二阶段载荷静态均不可见，“加壳”断言未获实测支持。
- 归类为[密码框诱导]，但实测 assets 中 15+ HTML/JS 均为广告渲染 SDK 模板（apn_omsdk.js、apn_vastvideo.html、compose_*.html 等），无银行或登录覆盖层页面；ui_pwd_hits 仅命中 password、login、signin、credential、webview 等泛化字符串，无真实 UI 密码框证据，应改判静默窃密投递子轨。
- MD 所称“一词微差服务名”与“空标题 Theme.NoDisplay”在 ground_truth 截断字段中无对应实测项，暂不可静态复核。
<!-- CLAUDE_AUDIT_END -->
