---
title: "[sample] Android_GoldDigger_2025ManifestPollution_1f2cd026（2025菲律宾政务马甲eGOVph GoldDigger：Manifest伪造属性名污染反解析+DPT壳+录屏摄麦窃密）"
category: 密码框诱导
platform: Android
family: GoldDigger-GoldFactory
sha256: 1f2cd0269f8cde9f431e19bbada71cbf7cb85998b1576b3a297ad9d03ee8a904
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\GoldDigger__1f2cd0269f.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GoldDigger__1f2cd0269f"
source_pool: Pool02_UTG_NoA11y
package_name: "com.jrsx.dkeczy.okgpu.jie"
year: 2025
target_sdk: 32
permission_count: 49
attack_surface: ["egov_impersonation", "accessibility_overlay_banking"]
coercion_mechanisms: ["philippines_egov_lure"]
evasion_techniques: ["dpt_packer_shell", "manifest_attribute_pollution"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密.md"
deception_subtype: mobile_banking_overlay
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] Android_GoldDigger_2025ManifestPollution_1f2cd026（2025菲律宾政务马甲eGOVph GoldDigger：Manifest伪造属性名污染反解析+DPT壳+录屏摄麦窃密）

> **一句话画像**：**2025 年**仿冒菲律宾官方数字政务平台 **`eGOVph`** 的 `GoldDigger` 实样（`com.jrsx.dkeczy.okgpu.jie`，49 权限，SDK 32，标志性 `CN=Th` MD5 证书）：采用 **DPT 加壳 + 二进制 Manifest 属性名污染**（注入 `________manifest____android_name=false` 等畸形属性干扰分析工具），借“ssoconnect 社会保障安全系统”逼开 `FocusService` 窃取网银与音视频画面。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `1f2cd0269f8cde9f431e19bbada71cbf7cb85998b1576b3a297ad9d03ee8a904` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `GoldDigger-GoldFactory` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.jrsx.dkeczy.okgpu.jie` / `2025` / `SDK 32` / `49 项` |
| 桌面显示名 / 无障碍列表服务名 | `eGOVph` / `eGOVph` |
| 签名证书主题（APK 深度解析） | `Common Name: Th, Organizational Unit: f238a43607d64834b84e8d4c69bd814c, Organization: f238a43607d64834b84e8d4c69bd814c, Locality: f238a43607d64834b84e8d4c69bd81` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `packed_or_encrypted` |
| 体积 | `17,491,665` 字节 |
| 本地 APK 实体路径 | [GoldDigger__1f2cd0269f.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GoldDigger__1f2cd0269f.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GoldDigger__1f2cd0269f.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/GoldDigger__1f2cd0269f/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GoldDigger__1f2cd0269f`) |
| 挂载主事件档案 | [[[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **二进制 XML 属性污染反解析对抗实证**：畸形 Manifest 属性名本身就是极强的恶意壳特征（合法商业应用绝不会出现此类下划线污染属性），反而成为 `SG` 高置信度检出信号。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：Manifest 属性名被污染注入伪造属性（如 ________manifest____android_name=false、________application____android_name=false）以干扰解析器；类名采用三段哈希包名 ca9cf3f1…/c73c7f09…/cb539d47… 与 c9573131… 双套壳命名；入口 Application/Co
- **核心申请链摘要**：DPT 壳保护的越南银行木马，以“ssoconnect 安全系统/社会保障办公室”伪安全伪政府身份，冷启动后经权限检查页与透明无痕 Activity 引导用户进入系统无障碍设置手动启用 FocusService，并在未启用时反复校验回跳，获权后开启录屏/摄像头/麦克风与远程指令通道。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_SECURITY_ANTIFRAUD, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_egov_impersonation_banking_trojan, android_binary_manifest_attribute_pollution`
  - 诱导/胁迫机制：`fake_philippines_egovph_and_ssoconnect_lure`
  - 规避与对抗特征：`forged_manifest_attr_pollution_anti_parser, dpt_shell_packer_plus_cn_th_md5_cert, three_segment_hex_hash_classnames`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验品牌-包名-官方签名强绑定、泄露 AOSP/Debug/全空字段/团伙模板证书（`CR1/CR2`、`CN=Th`、NP 南京）、伪造 `isAccessibilityTool=true`、Manifest 属性名污染、伪字体/伪 JSON 加密载荷、QS Tile 非标准入口及多系统图标别名异常。
  - **HSDR（高敏行为识别）**：拦截 700ms–15s 高频拒权循环跳转、越锁屏透明 Activity、运行期 `DexClassLoader`/`Application.attach` 反射解密、`EXTRA_COMPONENT_NAME` 直达无障碍开关及 Xposed 系统设置篡改。
  - **page-tagger / 3B-Agent（语义研判）**：识别动态换标 HTML、按语种变脸伪装、俄语故意错拼避检、“绕过受限设置”显式教唆按钮及“一词替换型”假系统保护名称，严守良性软件误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：libdpt 壳（packer_hits=[libdpt]）使 dex 主体被加密，静态仅达 manifest/权限与壳外字符串边界。
- **落盘二进制精确校验**：`SHA-256 = 1f2cd0269f8cde9f431e19bbada71cbf7cb85998b1576b3a297ad9d03ee8a904` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GoldDigger__1f2cd0269f.apk)

**实证复核摘要**：GoldDigger 仿冒菲律宾 eGOVph 的 DPT 加壳样本，manifest 层实测 a11y 服务、悬浮窗、设备管理权限与短信/通讯录面，配合 login/cvv 串支撑银行覆盖窃密定位；壳加密使 Manifest 属性污染、证书主题与录屏摄麦等细节处于静态不可复核边界，SG 层表述须按实测重写。

**本地磁盘实测证据锚点**：
- packer_hits=[libdpt] 且 assets 与 lib 下多 ABI 可见 libdpt.so；a11y_and_perm_hits 同时含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW、BIND_DEVICE_ADMIN 与 READ/RECEIVE/SEND_SMS、QUERY_ALL_PACKAGES、READ_CONTACTS、WRITE_SETTINGS
- ui_pwd_hits 含 login 与 cvv；dex 主体受壳加密，静态证据止于 manifest/权限与壳外字符串

**自查纠偏记录（较旧版报告修正项）**：
- MD 将 SG 与 page-tagger 列为可解层：libdpt 加壳使 SG 不成立，html_assets 为空使 page-tagger 缺失网页文本载体
- MD 的 Manifest 属性污染、CN=Th 证书与录屏摄麦细节在 ground_truth 无实测字段对应（cert_files 仅见 META-INF/F238A436.RSA），受 DPT 壳限制不可静态复核
<!-- CLAUDE_AUDIT_END -->
