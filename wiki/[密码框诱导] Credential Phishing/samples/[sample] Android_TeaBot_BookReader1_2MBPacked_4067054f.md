---
title: "[sample] Android_TeaBot_BookReader1_2MBPacked_4067054f（TeaBot 18权限电子书马甲BookReader：1.2MB加密载荷+随机大小写组件FkaANaoAwiNapL0~L16）"
category: 密码框诱导
platform: Android
family: TeaBot-Anatsa
sha256: 4067054f202cc8e87557915783d4468b54985c5cc7b0b57df98ffbb106475196
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\TeaBot__4067054f20.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\TeaBot__4067054f20"
source_pool: Pool03_StaticOnly
package_name: "trust.royal.vibrant"
year: 2022
target_sdk: 30
permission_count: 18
attack_surface: ["android_apk", "accessibility_service"]
coercion_mechanisms: ["bank_overlay_lure", "accessibility_permission_abuse"]
evasion_techniques: ["native_libs_in_assets", "asset_staged_payload"]
solvable_layers: ["HSDR"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] Android_TeaBot_BookReader1_2MBPacked_4067054f（TeaBot 18权限电子书马甲BookReader：1.2MB加密载荷+随机大小写组件FkaANaoAwiNapL0~L16）

> **一句话画像**：18 权限 `TeaBot` 电子书马甲 `BookReader`（`trust.royal.vibrant`，SDK 30，泄露 AOSP 测试密钥）：将全部诱导流与银行覆盖层藏于 **1.2 MB 加密载荷**，主包所有组件名均随机化（`FkaANaoAwiNapL0~L16`）且彻底省略无障碍 `description` 与 `settingsActivity`。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `4067054f202cc8e87557915783d4468b54985c5cc7b0b57df98ffbb106475196` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `TeaBot-Anatsa` |
| 包名 / 年份 / `targetSdk` / 权限数 | `trust.royal.vibrant` / `2022` / `SDK 30` / `18 项` |
| 桌面显示名 / 无障碍列表服务名 | `BookReader` / `无（acsssyseryesyse.xml 未设置 android:description 与 android:settingsActivity，服务在系统无障碍列表中无说明文字）` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `packed_or_encrypted` |
| 体积 | `2,982,939` 字节 |
| 本地 APK 实体路径 | [TeaBot__4067054f20.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TeaBot__4067054f20.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TeaBot__4067054f20.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/TeaBot__4067054f20/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\TeaBot__4067054f20`) |
| 挂载主事件档案 | [[[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马]] |

## 2. 实际攻击手法与静态逆向实证

- **极低权限工具马甲 + 1.2 MB 高熵加密块**：与 `QR Code Scanner`、`PDF Text Recognition` 共同印证 TeaBot 办公阅读类马甲集群特征。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：全部组件与类名使用随机大小写拼接（FkaANaoAwiNapL0~L16、FkaANaoAwiNapL2 为无障碍服务、L9 为 LAUNCHER 入口）；服务无 description 以在系统无障碍列表隐藏说明；多个 Activity 的 android:label 为无意义随机串（如 zroedypdagjjuhjrmcferohxeud）或空字符串；inject 包
- **核心申请链摘要**：BookReader 外壳下用随机化组件名 + 无描述的无障碍服务 + 1.2MB 加密载荷隐藏实现，静态只能确认其已声明读取任意界面、模拟手势、拦截短信与悬浮窗覆盖的完整银行木马能力，引导用户开启无障碍的具体页面流转藏在解密载荷内。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_MULTI_ALIAS_CAMOUFLAGE, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_packed_bookreader_banking_trojan`
  - 诱导/胁迫机制：`fake_bookreader_utility_disguise`
  - 规避与对抗特征：`1_2mb_encrypted_banker_payload_18_perms, random_case_components_and_blank_a11y_desc, leaked_aosp_test_key`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 主包仅见 password/login/signin/credential/bank/cvv 等明文串，未见可核验的完整假密码框 UI 流程，覆盖层实体据报在加密载荷内，SG 层证据不足。
- **落盘二进制精确校验**：`SHA-256 = 4067054f202cc8e87557915783d4468b54985c5cc7b0b57df98ffbb106475196` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TeaBot__4067054f20.apk)

**实证复核摘要**：实测 APK 为单 dex、123 条目，manifest 暴露无障碍绑定、悬浮窗与短信读写等至少 25 项权限，字符串层命中 bank/cvv/password/webview，具备银行凭据覆盖层窃取能力；核心诱导与覆盖层逻辑据报藏于加密载荷，静态仅达元数据与字符串层，结论受静态边界约束。

**本地磁盘实测证据锚点**：
- 实测 manifest 含 BIND_ACCESSIBILITY_SERVICE、SYSTEM_ALERT_WINDOW、READ_SMS、RECEIVE_SMS、SEND_SMS、QUERY_ALL_PACKAGES 等至少 25 项权限；a11y_and_perm_hits 同时命中 AccessibilityService 与 AccessibilityNodeInfo。
- APK 共 123 个条目、dex_count=1，原生库位于 assets/armeabi-v7a/libNetworkTest.so 与 assets/arm64-v8a/libsm_mq.so；ui_pwd_hits 命中 password/login/signin/credential/cvv/bank/webview。

**自查纠偏记录（较旧版报告修正项）**：
- MD 与标题均称 18 权限，但 ground_truth 的 manifest_permissions 已列出 25 项且列表仍在截断处（REQUEST_IGNORE_BA...），权限计数与实际不符。
- MD 强调 1.2MB 加密载荷，但 ground_truth 的 packer_hits 为空，未见已知壳签名；加密或打包判断仅来自 MD 描述，缺少实测壳特征支持。
<!-- CLAUDE_AUDIT_END -->
