---
title: "[sample] APT_Windshift_WindTapeSigned_7677fa6c（Windshift APT有效签名WindTape/lsd.app：Developer ID Caren Van+自定义URL协议绕过交互驻留）"
category: APT攻击
platform: macOS
family: WindTape-Windshift
sha256: 7677fa6c8c0739ae3bdd53332df4f045e273dfe7a1fddbc32b4fefc4cad16ed3
archive_sha256: 19fdeeb20ceffead1f71b14af95f5ca0d64e23ac7587d3a40afb9d71b72435cc
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\7677fa6c8c0739ae\\lsd"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\WindTape.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_signed_apt_payload", "developer_id_certificate_abuse"]
coercion_mechanisms: ["no_static_user_coercion_evidence"]
evasion_techniques: ["valid_apple_developer_id_signature", "system_daemon_name_masquerade"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Windshift组织WindTape与WindTail滥用自定义URL协议与合法开发者签名定向渗透macOS案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Windshift组织WindTape与WindTail滥用自定义URL协议与合法开发者签名定向渗透macOS案.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5·系统马甲/隐身延迟突袭：有效开发者签名 + 系统服务名 `lsd` 的侧载应用，写登录项后延迟拉起子进程/下载二阶段（对应鸿蒙侧伪装系统组件包名 + 登录自启后延迟突袭）"
---
# [sample] APT_Windshift_WindTapeSigned_7677fa6c（Windshift APT有效签名WindTape/lsd.app：Developer ID Caren Van+自定义URL协议绕过交互驻留）

> **一句话画像**：中东定向间谍组织 `Windshift` 的代表性实样 `WindTape / lsd.app`（78.7 KB，`CFBundleIdentifier=lock.com.lsd`，图标名 `ACR_App`）：持有有效苹果开发者证书 **`Developer ID Application: Caren Van (4F9G49SUXB)`** 并借用系统 LaunchServices 守护进程名 `lsd` 伪装，通过钓鱼页结合 Safari 自动解压与自定义 URL Scheme 触发静默落地窃密。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `7677fa6c8c0739ae3bdd53332df4f045e273dfe7a1fddbc32b4fefc4cad16ed3` |
| 归档包 SHA-256 | `19fdeeb20ceffead1f71b14af95f5ca0d64e23ac7587d3a40afb9d71b72435cc` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS` / `WindTape-Windshift` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `WindTape/lsd.app/Contents/MacOS/lsd` / `78,704` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Developer ID Application: Caren Van (4F9G49SUXB)` (`id=lock.com.lsd`) |
| 静态高敏行为命中 | `app_data_harvest, browser_or_wallet_theft, installer_or_dmg_wrapper` |
| 本地解包实体路径 | [lsd](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7677fa6c8c0739ae/lsd) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7677fa6c8c0739ae\lsd`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [WindTape.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/WindTape.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\WindTape.zip`) |
| 挂载主事件档案 | [[[APT] Windshift组织WindTape与WindTail滥用自定义URL协议与合法开发者签名定向渗透macOS案]] |

## 2. 实际攻击手法与静态逆向实证

- **APT 冒用系统进程名 + 合法开发者签名实证**：`Info.plist` 与签名头同时锁定 `lock.com.lsd`、`Developer ID Application: Caren Van (4F9G49SUXB)` 及 `Main.storyboardc` 隐蔽入口，证明国家级 macOS APT 长期通过购买/盗用有效开发者证书规避 Gatekeeper。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_custom_url_scheme_trigger, macos_signed_apt_spyware`
  - 诱导/胁迫机制：`spear_phish_link_safari_auto_unzip_lure`
  - 规避与对抗特征：`valid_apple_developer_id_caren_van, system_daemon_lsd_name_spoofing`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 78,704 字节签名 Mach-O 的明文抽取仅得 Apple plist DTD 与 CRL/OCSP 系统地址，无恶意行为字符串，SG 静态特征层不可靠，应剔除 SG、仅保留运行期 HSDR 与 3B-Agent。
- **落盘二进制精确校验**：`SHA-256 = 7677fa6c8c0739ae3bdd53332df4f045e273dfe7a1fddbc32b4fefc4cad16ed3` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7677fa6c8c0739ae/lsd)

**实证复核摘要**：lsd 经实测为 78,704 字节 64 位 Mach-O，签名链 Apple Certification Authority → Developer ID Certification Authority → Developer ID Application: Caren Van (4F9G49SUXB) 与报告一致，有效签名滥用属实。但 ground_truth 的明文行为抽取仅返回 Apple plist DTD 与 CRL/OCSP 系统地址，未出现任何窃密、自定义 URL Scheme 或 C2 字符串，MD 中 app_data_harvest、browser_or_wallet_theft、CFBundleIdentifier=lock.com.lsd 等论断无法复现。该样本静态层面应诚实界定为不透明二进制，SG 特征层不可依赖，恶意判定只能依托 HSDR 运行期行为与 3B-Agent，后续需补完整字符串表与反汇编证据。

**本地磁盘实测证据锚点**：
- 实测 lsd 为 78,704 字节 64 位 Mach-O，SHA-256 与报告一致。
- 签名链完整：Apple Certification Authority → Developer ID Certification Authority → "Developer ID Application: Caren Van (4F9G49SUXB)"，有效开发者签名属实。
- 明文抽取仅见 Apple plist DTD 与 CRL/OCSP 系统地址（hxxp://crl[.]apple[.]com/root[.]crl0、hxxp://ocsp[.]apple[.]com/ocsp-devid010 等），未见 C2、URL Scheme 或窃密相关字符串。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 CFBundleIdentifier=lock.com.lsd、图标名 ACR_App、自定义 URL Scheme、Safari 自动解压与 app_data_harvest/browser_or_wallet_theft 行为，但 ground_truth 的 bin_beh 仅含 Apple plist DTD 与 CRL/OCSP 系统地址，无任何对应逐字节证据。
- MD「静态高敏行为命中」三项（app_data_harvest, browser_or_wallet_theft, installer_or_dmg_wrapper）在实测字符串抽取中均无支撑，疑为初筛标签继承而非本地取证所得。
- 有效签名链、78,704 字节体积与 SHA-256 与实测一致，元数据层面无矛盾。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`apt_spearphish_chain`）
- **对应鸿蒙 PC 模拟目标**：黑5·系统马甲/隐身延迟突袭：有效开发者签名 + 系统服务名 `lsd` 的侧载应用，写登录项后延迟拉起子进程/下载二阶段（对应鸿蒙侧伪装系统组件包名 + 登录自启后延迟突袭）
- **界面诱骗规格（UI 复现要素）**：无静态可证的前端诱骗界面：[实测] high_value_strings=[]、无 NSAlert/osascript/密码框文案；pt_dossier 虽标 行为1A/PWD_DIALOG，但 sanitized_dialogs 为空且仅 archive_name_match，[同族参考] 只能参考 Windshift 的鱼叉投递链（仿冒文档/自定义 URL scheme 唤起），不得据此虚构假密码框原文。窗口载体=无独立诱骗窗。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): [实测] 78,704 字节、AppKit 已签名应用 `lsd`；[MD] Windshift 定向鱼叉，借自定义 URL 协议/仿冒文档触发。
- Step 2 (身份伪装/绕过): [实测] 持有 Apple Developer ID 签名，signing_id=`lock.com.lsd`，证书为 `Developer ID Application: Caren Van (4F9G49SUXB)`；有效签名使其绕过 Gatekeeper 拦截，二进制名 `lsd` 冒充系统服务。
- Step 3 (诱骗界面与交互): [实测] 无弹窗字符串；AppKit 代理方法 applicationWillHide:/applicationDidHide:/applicationWillUnhide: 支持窗口静默隐藏；[静态边界] pt_dossier 的行为1A 断言无字节支撑。
- Step 4 (关键系统API/命令调用): [实测] _LSSharedFileListCreate/_LSSharedFileListInsertItemURL/_kLSSharedFileListSessionLoginItems 写登录项；_OBJC_CLASS_$_NSTask 起子进程；sendSynchronousRequest:returningResponse:error: 同步 HTTP 下载。
- Step 5 (窃密/持久化/外传): [实测] 登录项自启 + NSTask 执行；[同族参考] 作为下载器后续拉取 WindTail 等二阶段载荷。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- code_sig：signed=true、signing_id=`lock.com.lsd`、cert=`Developer ID Application: Caren Van (4F9G49SUXB)`
- api_symbols：_LSSharedFileListCreate/_LSSharedFileListInsertItemURL/_kLSSharedFileListSessionLoginItems（登录项持久化）
- api_symbols：_OBJC_CLASS_$_NSTask + objc `sendSynchronousRequest:returningResponse:error:`（子进程与同步下载）
- objc_methods：applicationWillHide:/applicationDidHide:/applicationWillUnhide:（AppKit 静默驻留代理）

> **静态 vs 动态边界诚实声明**：签名、LSSharedFileList 登录项、NSTask 与同步下载均为字节级实证；样本无任何弹窗/密码框明文，pt_dossier（archive_name_match）所称行为1A 无 sanitized_dialogs 支撑，故诱骗原文留空并标注边界（按方案A 保留 APT 赛道）。
<!-- HARMONYOS_REPRO_END -->
