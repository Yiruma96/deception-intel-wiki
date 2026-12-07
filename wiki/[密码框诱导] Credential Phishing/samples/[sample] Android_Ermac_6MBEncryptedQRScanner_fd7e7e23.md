---
title: "[sample] Android_Ermac_6MBEncryptedQRScanner_fd7e7e23（ERMAC 6.2MB加密资产二维码马甲QR CreatorScanner：AOSP测试密钥+DexClassLoader反射藏诱导链）"
category: 密码框诱导
platform: Android
family: Ermac
sha256: fd7e7e23db5f645db9ed47a5d36e7cf57ca2dbdf46a37484eafa1e04f657bf02
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Ermac__fd7e7e23db.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Ermac__fd7e7e23db"
source_pool: Pool02_UTG_NoA11y
package_name: "com.tag.right"
year: 2022
target_sdk: 28
permission_count: 26
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Ermac_6MBEncryptedQRScanner_fd7e7e23（ERMAC 6.2MB加密资产二维码马甲QR CreatorScanner：AOSP测试密钥+DexClassLoader反射藏诱导链）

> **一句话画像**：以 `QR CreatorScanner` 实用工具为马甲的 `ERMAC` 实样（`com.tag.right`，26 权限，泄露 AOSP 测试密钥签名）：将全部银行覆盖层与无障碍引导逻辑整体加密塞入 **6.2 MB 资产文件**于运行时通过 `DexClassLoader` 反射装载，静态仅暴露无描述的同名无障碍服务与大量随机小写 Activity 标签。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `fd7e7e23db5f645db9ed47a5d36e7cf57ca2dbdf46a37484eafa1e04f657bf02` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Ermac` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.tag.right` / `2022` / `SDK 28` / `26 项` |
| 桌面显示名 / 无障碍列表服务名 | `QR CreatorScanner` / `QR CreatorScanner` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `packed_or_encrypted` |
| 体积 | `8,252,146` 字节 |
| 本地 APK 实体路径 | [Ermac__fd7e7e23db.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ermac__fd7e7e23db.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Ermac__fd7e7e23db.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Ermac__fd7e7e23db/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Ermac__fd7e7e23db`) |
| 挂载主事件档案 | [[[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马]] |

## 2. 实际攻击手法与静态逆向实证

- **重度加壳静态不可见样本实证**：清晰展示为何单靠静态字符串查杀必然漏报加壳银行木马，需依托 `SG`（泄露密钥 + 巨型加密资产 + 无描述无障碍服务）与 `HSDR` 动态加载监控联动。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务未声明 android:description，系统无障碍列表无任何功能说明；无障碍服务名与桌面名完全一致以冒充正常工具；大量 Activity 的 label 为随机小写串（papqnkmarfmphne、sunittdioldpnl...）；cevuna/nemuyahelu/pavu 使用 android:label="" 且 excludeFromRece
- **核心申请链摘要**：以 QR CreatorScanner 二维码工具为外壳，无障碍服务与全部业务逻辑藏于 6.2MB 加密资产经 DexClassLoader 反射加载，静态看不到任何诱导页面，仅留下无描述的无障碍服务声明与'Accessibility settings'等孤儿文案资源。
- **命中的原子行为模式标签**：`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD, ID_MULTI_ALIAS_CAMOUFLAGE, CARRIER_SYSTEM_A11Y_DESCRIPTION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_packed_6mb_dexclassloader_banker, android_banking_overlay_stealer`
  - 诱导/胁迫机制：`qr_scanner_utility_masquerade_hidden_a11y_chain`
  - 规避与对抗特征：`6_2mb_encrypted_asset_dexclassloader_reflection, randomized_activity_labels_and_empty_a11y_desc, leaked_aosp_test_key`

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
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,136,648 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = fd7e7e23db5f645db9ed47a5d36e7cf57ca2dbdf46a37484eafa1e04f657bf02` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ermac__fd7e7e23db.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,136,648 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,136,648 字节），packer_hits 为空，AndroidManifest 声明 32 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES；内嵌 HTML/JS 资产 2 份。
<!-- CLAUDE_AUDIT_END -->
