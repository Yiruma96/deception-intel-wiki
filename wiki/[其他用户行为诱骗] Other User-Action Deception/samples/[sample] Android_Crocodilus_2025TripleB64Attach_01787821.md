---
title: "[sample] Android_Crocodilus_2025TripleB64Attach_01787821（2025 Android 15 Crocodilus银行木马：字符串反转+三重Base64反射劫持Application.attach解密encroc）"
category: 密码框诱导
platform: Android
family: Crocodilus
sha256: 0178782131396a7fe379de4a244a6bc7896646fdbf824fcb8cb815efe1ac2d81
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Crocodilus__0178782131.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Crocodilus__0178782131"
source_pool: Pool03_StaticOnly
package_name: "shore.footprint"
year: 2025
target_sdk: 35
permission_count: 26
attack_surface: ["reflective_encrypted_dex_loader", "accessibility_and_device_admin"]
coercion_mechanisms: ["dynamic_lure_unverified", "sms_interception"]
evasion_techniques: ["encrypted_dex_assets", "application_attach_reflection"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_Crocodilus_2025TripleB64Attach_01787821（2025 Android 15 Crocodilus银行木马：字符串反转+三重Base64反射劫持Application.attach解密encroc）

> **一句话画像**：**2025 年 Android 15（`targetSdk=35`）** `Crocodilus` 纯壳实样（`shore.footprint`，26 权限，构建器时间戳证书 `CN=App1747820286, OU=CR1, O=CR2, C=GB`）：将隐藏 Application 类名经 **字符串反转 + 三重 Base64** 混淆后反射劫持 `Application.attach` 解密 `encroc*.enc`/`lib*.so` 释放助记词恐吓与波兰 `Allegro Kupony`/银行覆盖层。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `0178782131396a7fe379de4a244a6bc7896646fdbf824fcb8cb815efe1ac2d81` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Crocodilus` |
| 包名 / 年份 / `targetSdk` / 权限数 | `shore.footprint` / `2025` / `SDK 35` / `26 项` |
| 桌面显示名 / 无障碍列表服务名 | `无（Manifest label 为资源引用，资源池未解出可读明文；字符串池出现 Allegro Kupony、Chrome 字样，疑为仿冒品牌标签，无法静态确` / `无标签（无障碍服务 shore.footprint.OBJAnztPYPZuC.YhnePlDEattFSD 未声明 android:label 与 android:descrip` |
| 签名证书主题（APK 深度解析） | `Common Name: App1747820286, Organizational Unit: CR1, Organization: CR2, Locality: None, State/Province: None, Country: GB` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `packed_or_encrypted` |
| 体积 | `2,154,045` 字节 |
| 本地 APK 实体路径 | [Crocodilus__0178782131.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Crocodilus__0178782131.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Crocodilus__0178782131.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Crocodilus__0178782131/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Crocodilus__0178782131`) |
| 挂载主事件档案 | [[[事件] Crocodilus十二小时助记词倒计时恐吓与篡改通讯录伪造银行客服木马]] |

## 2. 实际攻击手法与静态逆向实证

- **Crocodilus 专属 `OU=CR1, O=CR2, C=GB` 证书指纹实证**：与同波 `b9ddc7c5`（`App1748349182`）共享完全一致的自动化构建器时间戳证书结构。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：包名 shore.footprint 与全部组件类名均为随机大小写串（OBJAnztPYPZuC.YhnePlDEattFSD、AcpBBjNZp.QQKxixqvxjGpl、qIJmDWDwffiQDR.*）；隐藏 Application 类名经字符串反转+三重 Base64 硬编码混淆；通过反射调用 Application.attach(Context) 并 setAc
- **核心申请链摘要**：纯壳样本：明文层只有反射劫持 Application.attach 的加载器，无障碍服务的诱导页面流转全部藏在整体加密的 encroc*.enc / lib*.so 二阶段载荷中，静态零可见。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, COERCE_NO_SKIP_NON_CANCELABLE, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH, DROPPER_STAGE1_INSTALL_OR_EMBEDDED, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_sdk35_reflective_packer_banker, android_crypto_seed_and_banking_overlay`
  - 诱导/胁迫机制：`allegro_kupony_and_chrome_spoofed_dynamic_lure`
  - 规避与对抗特征：`targetsdk_35_reversed_triple_base64_classname, reflection_application_attach_encroc_loader, builder_cert_ou_cr1_o_cr2_gb`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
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
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 该 APK 仅有 password、signin、bank 等字符串级 UI 线索，没有任何可验证的密码框或覆盖层 UI；因此 SG 层无法据此判定密码框诱导，只能识别静默投递器的行为边界。
- **落盘二进制精确校验**：`SHA-256 = 0178782131396a7fe379de4a244a6bc7896646fdbf824fcb8cb815efe1ac2d81` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Crocodilus__0178782131.apk)

**实证复核摘要**：该 APK（shore.footprint，targetSdk=35，sha256 与 MD 一致）实测为携带无障碍、设备管理员与 SMS 权限的反射式加密 dex 加载器，网络与短信攻击面完整，但加密 payload 未静态展开。ground_truth 无任何可验证的假密码框或银行覆盖层，按严苛拆分口径应归为静默窃密投递器子轨。

**本地磁盘实测证据锚点**：
- dex_count=3（classes.dex 加 assets/encroc1.dex、encroc2.dex），另有 10 个 assets/lib*.so，packer_hits 为空，核心逻辑藏于加密 dex，静态可见面受限。
- a11y_and_perm_hits 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、BIND_DEVICE_ADMIN、READ_SMS、RECEIVE_SMS、SEND_SMS，而 ui_pwd_hits 仅为 password、signin、bank 字符串，无任何 UI 密码框实证。

**自查纠偏记录（较旧版报告修正项）**：
- MD 将样本归类为[密码框诱导]，但检测标记为 CRED_NO_OVERLAY，且 ground_truth 中未见可验证的密码框或银行覆盖层，仅命中 password、signin、bank 字符串
<!-- CLAUDE_AUDIT_END -->
