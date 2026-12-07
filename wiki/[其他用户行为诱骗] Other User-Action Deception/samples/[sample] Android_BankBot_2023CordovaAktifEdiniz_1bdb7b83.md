---
title: "[sample] Android_BankBot_2023CordovaAktifEdiniz_1bdb7b83（2023 BankBot 14权限Cordova壳Asistan：土语祈使句Aktif Ediniz同时冒充无障碍与设备管理员标签）"
category: 密码框诱导
platform: Android
family: BankBot
sha256: 1bdb7b83f3964b84d03694bbbc66a02f5a270043b8ac635932d9de12b81b172e
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\BankBot__1bdb7b83f3.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\BankBot__1bdb7b83f3"
source_pool: Pool02_UTG_NoA11y
package_name: "melt.pull.leg"
year: 2023
target_sdk: 29
permission_count: 14
attack_surface: ["cordova_nativesettings_a11y_jump", "aes_packed_banking_dex"]
coercion_mechanisms: ["dual_label_aktif_ediniz_lure", "imperative_permission_activation"]
evasion_techniques: ["cordova_shell_wrapper", "aes_encrypted_payload"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_BankBot_2023CordovaAktifEdiniz_1bdb7b83（2023 BankBot 14权限Cordova壳Asistan：土语祈使句Aktif Ediniz同时冒充无障碍与设备管理员标签）

> **一句话画像**：2023 年仅 14 权限的 Cordova 跨平台壳 `BankBot` 实样（`melt.pull.leg` / `Asistan`，AOSP 密钥）：通过通用 `NativeSettings` 插件静默跳转无障碍设置，巧妙将无障碍服务与 `DeviceAdmin` 双双命名为土耳其语祈使句 **`Aktif Ediniz`（“请激活”）**且清空描述，诱导用户顺从点击后解密 AES 银行木马。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `1bdb7b83f3964b84d03694bbbc66a02f5a270043b8ac635932d9de12b81b172e` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `BankBot` |
| 包名 / 年份 / `targetSdk` / 权限数 | `melt.pull.leg` / `2023` / `SDK 29` / `14 项` |
| 桌面显示名 / 无障碍列表服务名 | `Asistan` / `Aktif Ediniz` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `packed_or_encrypted` |
| 体积 | `3,616,948` 字节 |
| 本地 APK 实体路径 | [BankBot__1bdb7b83f3.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BankBot__1bdb7b83f3.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BankBot__1bdb7b83f3.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/BankBot__1bdb7b83f3/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\BankBot__1bdb7b83f3`) |
| 挂载主事件档案 | [[[事件] 土耳其仿冒HGS高速过路费欠费短信高仿政务网页盗刷银行卡]] |

## 2. 实际攻击手法与静态逆向实证

- **指令式动词短语充当系统服务名（心理暗示诱导）**：与“点击这里”“开启保护”属同类“以动作指令替代真实服务名”欺骗手法。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务标签为祈使句“Aktif Ediniz”（请将其激活）而非功能名，且 android:description 完全缺失，系统列表无任何用途说明；同一句“Aktif Ediniz”被复用到 DeviceAdmin receiver 标签，制造“必须激活”的一致性暗示；应用名 Asistan 与内部 app.xml 的 appname=IG Plus 不一致；全部类名
- **核心申请链摘要**：以 Cordova 网页壳（桌面名 Asistan）通过通用 NativeSettings 插件从页面内静默跳转系统无障碍设置，并在列表中投放一个描述为空、仅显示土耳其语祈使句“Aktif Ediniz”的高危无障碍服务，真正实现藏于 AES 加密的二阶段 Dex 载荷。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_NO_SKIP_NON_CANCELABLE, ID_SYSTEM_OR_BRAND_IMPERSONATION, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_cordova_nativesettings_a11y_jump, android_aes_packed_banking_dex`
  - 诱导/胁迫机制：`imperative_turkish_please_activate_dual_label_cue`
  - 规避与对抗特征：`only_14_perms_cordova_wrapper_aes_dex, identical_aktif_ediniz_label_on_a11y_and_device_admin, leaked_aosp_test_key`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：无障碍与设备管理员双「请激活」标签叠加 READ_SMS 等权限构成静态门控信号，但 AES 打包载荷使 SG 仅能覆盖壳层。
- **落盘二进制精确校验**：`SHA-256 = 1bdb7b83f3964b84d03694bbbc66a02f5a270043b8ac635932d9de12b81b172e` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BankBot__1bdb7b83f3.apk)

**实证复核摘要**：实测约 3.6 MB 的 Cordova 壳 APK，静态可确认无障碍/设备管理员双标签诱导与 SMS 高危权限，属权限诱导型投递器而非已验证的密码框钓鱼。银行载荷经 AES 打包且未解包，最终覆盖层/窃密行为无法静态证实，结论止于 static_metadata_plus_beh_boundary。

**本地磁盘实测证据锚点**：
- APK 仅含 classes.dex（dex_count=1，无 so；packer_hits 为空），manifest 声明 BIND_ACCESSIBILITY_SERVICE、BIND_DEVICE_ADMIN、READ_SMS、RECEIVE_SMS、SEND_SMS 等权限，a11y_and_perm_hits 同时命中 AccessibilityService 与 AccessibilityNodeInfo
- 包名 melt.pull.leg；本地 HTML 资产为 msa/signup[.]live[.]com 等微软登录库资源及 mraid.js 广告 SDK 文件，未发现攻击者构造的密码输入界面

**自查纠偏记录（较旧版报告修正项）**：
- 目录归为[密码框诱导]，但 ground_truth 无任何已验证的伪造密码框或覆盖层 UI；ui_pwd_hits 关键词主要来自内置微软登录/MRAID 广告库资源，而非攻击者页面
- MD 称 AES 打包银行 dex 与仅 14 权限，ground_truth 未见解包验证且 manifest_permissions 被截断，权限与载荷行为均未全量核实
<!-- CLAUDE_AUDIT_END -->
