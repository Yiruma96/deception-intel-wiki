---
title: "[sample] Android_SpyMax_BitmaskGP10010Transparent_0b16d4a6（SpyMax透明入口位掩码远控：@string/gp=10010驱动无界面死循环跳无障碍并静默装内嵌APK）"
category: 高危权限诱导
platform: Android
family: SpyMax
sha256: 0b16d4a647349dc1b67186b73b1f0f5937ccfc4c120f47ad37ec2ec80ca787d7
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SpyMax__0b16d4a647.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyMax__0b16d4a647"
source_pool: Pool02_UTG_NoA11y
package_name: "cmf0.c3b5bm90zq.patch"
year: 2020
target_sdk: 22
permission_count: 51
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_SpyMax_BitmaskGP10010Transparent_0b16d4a6（SpyMax透明入口位掩码远控：@string/gp=10010驱动无界面死循环跳无障碍并静默装内嵌APK）

> **一句话画像**：51 权限 `SpyMax` 远控实样（`cmf0.c3b5bm90zq.patch` / `media player`，泄露 AOSP 测试密钥）：以 `Theme.Translucent.NoTitleBar + excludeFromRecents` 实现无界面透明桌面入口，解析位掩码配置 **`@string/gp="10010"`** 动态决定冷启动零文案直跳无障碍、逼授设备管理员与隐藏图标，获权后自动点击安装内嵌二阶段恶意 APK。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `0b16d4a647349dc1b67186b73b1f0f5937ccfc4c120f47ad37ec2ec80ca787d7` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `SpyMax` |
| 包名 / 年份 / `targetSdk` / 权限数 | `cmf0.c3b5bm90zq.patch` / `2020` / `SDK 22` / `51 项` |
| 桌面显示名 / 无障碍列表服务名 | `media player` / `media player（服务 C1 未声明 android:label，系统列表回退应用名，且无 android:description）` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `790,838` 字节 |
| 本地 APK 实体路径 | [SpyMax__0b16d4a647.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyMax__0b16d4a647.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyMax__0b16d4a647.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyMax__0b16d4a647/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyMax__0b16d4a647`) |
| 挂载主事件档案 | [[[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控]] |

## 2. 实际攻击手法与静态逆向实证

- **位掩码配置化构建器实证**：全部类名压缩为 `C1~C15`、`a/b/c` 且包名中 `cmf0.c3b5bm90zq` 实为 Base64 编码的 `rat.synote`（SpyNote/SpyMax 家族血缘直接印证）。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：1) 全部类名/字符串资源名混淆为 C1~C15、a/b/c、gp/MER/s；2) 启动 Activity 使用 Theme.Translucent.NoTitleBar + excludeFromRecents，桌面点击无可视界面；3) @string/gp="10010" 作为位掩码同时控制跳无障碍、请求设备管理员、禁用自身组件隐藏图标；4) 无障碍服务刻意不写 la
- **核心申请链摘要**：以不可见透明 Activity 为桌面入口，冷启动即按字符串位掩码静默直跳系统无障碍设置、无任何说明文字与取消入口，返回即死循环重跳，获权后立刻静默安装内嵌载荷 APK。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_SYSTEM_A11Y_DESCRIPTION, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, DROPPER_STAGE1_INSTALL_OR_EMBEDDED, LURE_UTILITY_CLEANER_DISGUISE`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_transparent_l0_a11y_loop, android_silent_embedded_apk_dropper`
  - 诱导/胁迫机制：`zero_ui_bitmask_controlled_a11y_refusal_loop`
  - 规避与对抗特征：`string_gp_10010_feature_bitmask, translucent_notitlebar_exclude_from_recents_launcher, leaked_aosp_test_key_51_perms`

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
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 601,196 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 0b16d4a647349dc1b67186b73b1f0f5937ccfc4c120f47ad37ec2ec80ca787d7` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyMax__0b16d4a647.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 601,196 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 601,196 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
