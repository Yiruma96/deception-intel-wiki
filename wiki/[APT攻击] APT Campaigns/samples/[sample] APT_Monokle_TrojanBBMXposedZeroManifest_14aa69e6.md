---
title: "[sample] APT_Monokle_TrojanBBMXposedZeroManifest_14aa69e6（俄罗斯STC APT Monokle木马化BBM：Manifest零无障碍声明+Xposed篡改Settings.Secure+HideApp隐身）"
category: APT攻击
platform: Android
family: Monokle-STC-APT
sha256: 14aa69e661332da6bbef5adf9ce3474cf320dab38423555fd0ec9f627c907a63
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Monokle__14aa69e661.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Monokle__14aa69e661"
source_pool: Pool02_UTG_NoA11y
package_name: "com.bbm"
year: 2019
target_sdk: 23
permission_count: 62
attack_surface: ["android-apt-trojanized-app"]
coercion_mechanisms: ["targeted-brand-impersonation"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] APT_Monokle_TrojanBBMXposedZeroManifest_14aa69e6（俄罗斯STC APT Monokle木马化BBM：Manifest零无障碍声明+Xposed篡改Settings.Secure+HideApp隐身）

> **一句话画像**：俄罗斯特种技术中心（STC）`Monokle` APT 重打包 **`com.bbm`（BlackBerry Messenger）** 实样（62 权限，全 `en` 占位自签证书）：与先前纳管的 Skype、Telegram 实样构成 **Monokle 跨三大主流 IM 重打包三联实证**——均不在 Manifest 注册无障碍服务，而是借 Xposed 钩子篡改 `Settings.Secure` 返回值静默自授权，并配套 `HideApp.ActivityHider` 与 `com.system.security_update` 伪系统模块隐匿。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `14aa69e661332da6bbef5adf9ce3474cf320dab38423555fd0ec9f627c907a63` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Android` / `Monokle-STC-APT` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.bbm` / `2019` / `SDK 23` / `62 项` |
| 桌面显示名 / 无障碍列表服务名 | `BBM` / `无——AccessService 未在 AndroidManifest 中声明为 <service>，系统无障碍列表不会出现该项，也无 android:label / androi` |
| 签名证书主题（APK 深度解析） | `Email Address: en@en.en, Common Name: en, Organizational Unit: en, Organization: en, Locality: en, State/Province: en, Country: en` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `39,479,875` 字节 |
| 本地 APK 实体路径 | [Monokle__14aa69e661.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Monokle__14aa69e661.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Monokle__14aa69e661.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Monokle__14aa69e661/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Monokle__14aa69e661`) |
| 挂载主事件档案 | [[[APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍]] |

## 2. 实际攻击手法与静态逆向实证

- **国家级移动间谍“零 UI/零注册”三联实证闭环**：完整覆盖 Skype (`024beb65`) + Telegram (`6eae6ac1`) + BBM (`14aa69e6`)，有力支撑评审委员会关于“端侧 `SG` 官方包名-证书绑定 + `HSDR` Hook/完整性校验补齐零 UI 盲区”的架构论证。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：载荷以 com.system.security_update（“系统安全更新”）与 com.smartagents.system_service 的伪系统命名冒充系统服务；配套 HideApp 模块（HideApp.ActivityHider / FileConstructorModule / RuntimeModule）用于隐藏组件与文件；签名主体为 EMAILADDRE
- **核心申请链摘要**：该样本不做任何用户引导：无障碍服务未在 Manifest 声明，改为用 Xposed 钩子把 Settings.Secure 的 enabled_accessibility_services/accessibility_enabled 读取结果篡改为自身组件与 "1"，实现零交互静默授权。
- **命中的原子行为模式标签**：`ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_trojanized_bbm_client, android_xposed_zero_manifest_a11y_hook`
  - 诱导/胁迫机制：`trojanized_blackberry_messenger_com_bbm_delivery`
  - 规避与对抗特征：`zero_manifest_accessibility_service_62_perms, xposed_hook_settings_secure_self_grant, hideapp_activityhider_and_fake_security_update_pkg`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验品牌-包名-官方签名强绑定、泄露 AOSP/Debug/全空字段/团伙模板证书（`CR1/CR2`、`CN=Th`、NP 南京）、伪造 `isAccessibilityTool=true`、Manifest 属性名污染、伪字体/伪 JSON 加密载荷、QS Tile 非标准入口及多系统图标别名异常。
  - **HSDR（高敏行为识别）**：拦截 700ms–15s 高频拒权循环跳转、越锁屏透明 Activity、运行期 `DexClassLoader`/`Application.attach` 反射解密、`EXTRA_COMPONENT_NAME` 直达无障碍开关及 Xposed 系统设置篡改。
  - **page-tagger / 3B-Agent（语义研判）**：识别动态换标 HTML、按语种变脸伪装、俄语故意错拼避检、“绕过受限设置”显式教唆按钮及“一词替换型”假系统保护名称，严守良性软件误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（3 DEX, 17,727,188 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 14aa69e661332da6bbef5adf9ce3474cf320dab38423555fd0ec9f627c907a63` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Monokle__14aa69e661.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（3 个 DEX 共 17,727,188 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, MediaProjection, PACKAGE_USAGE_STATS, READ_CONTACTS，归类为 `apt_spearphish_chain`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 3 个未加壳 DEX（总计 17,727,188 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, MediaProjection, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS；内嵌 HTML/JS 资产 15 份。
<!-- CLAUDE_AUDIT_END -->
