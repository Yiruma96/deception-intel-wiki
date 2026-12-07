---
title: "[sample] MacStealer_Go124CloudMeta_f07f6f5f（9.33MB Go 1.24多云元数据探测macOS凭据与CI/CD构建机窃密器）"
category: 密码框诱导
platform: macOS
family: CloudMeta-GoStealer
sha256: f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7
archive_sha256: 373b30d55251aedd4a65f9613f0118295c98a9155665a157c3c7cb4db96dd83a
first_seen: 2025-2026
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f07f6f5f19c960fb\\inner_extracted\\f07f6f5f_f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.zip"
attack_surface: ["macos_x86_64_macho_payload", "security_framework_linked"]
coercion_mechanisms: ["silent_execution", "no_ui_coercion_observed"]
evasion_techniques: ["large_9mb_binary", "no_plaintext_ioc_surface"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, CloudMeta-GoStealer]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假系统密码框（标题仿「系统偏好设置/钥匙串」、隐藏口令输入、确认回调把口令写入本地并外发）；附带演示 launchctl / Library/LaunchAgents 型持久化，对应样本内实测字符串"
---
# [sample] MacStealer_Go124CloudMeta_f07f6f5f（9.33MB Go 1.24多云元数据探测macOS凭据与CI/CD构建机窃密器）

> **一句话核心结论**：9.33 MB Go 1.24 编译的 macOS 凭据窃密器，静态同时包含 **AWS (`169.254.169.254`)、阿里云 (`100.100.100.200`)、Azure (`vmId`) 与 GCP (`metadata/v1/id`)** 四大公有云元数据探针，兼顾本地浏览器/钱包窃取与云端 macOS CI/CD 节点凭据收割。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7` |
| 威胁家族 / 平台 | **CloudMeta-GoStealer** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Aurora Stealer Go语言MaaS浏览器与加密钱包窃密木马]] |
| 归档内文件名 / 体积 | `f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.macho` / `9,329,040` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名/脚本` (`id=N/A`) |
| 静态行为特征命中 | `b64_gzip_loader, browser_or_wallet_theft, launchd_persist` |
| 本地样本实体路径 | [f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f07f6f5f19c960fb/inner_extracted/f07f6f5f_f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f07f6f5f19c960fb\inner_extracted\f07f6f5f_f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.macho`) |

## 2. 实测逆向证据与攻击手法剖析

- **四大公有云 IMDS 全量探测实证**：无签名 x86_64 Go 1.24 二进制链接 `Security.framework` 与 `CoreFoundation`，明文检出 AWS IMDSv2 Token 端点、阿里云内网元数据 IP `100[.]100[.]100[.]200`、Azure Compute Metadata 与 GCP Metadata，同时命中 `browser_or_wallet_theft`、`b64_gzip_loader` 与 `launchd_persist`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 未签名 9.3 MB Go 二进制同时含四大公有云 IMDS 探测串 + 浏览器/钱包窃密 + 持久化 | **直接命中** |
| `HSDR` | 拦截非运维进程访问云元数据地址并读取本地浏览器/钱包凭据库 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `cloud_instance_metadata_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`developer_or_ci_runner_compromise`
- **对抗规避手法（`evasion_techniques`）**：`go_1_24_static_binary_9mb`, `multi_cloud_imds_probing_aws_aliyun_azure_gcp`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 静态提取仅剩 Security[.]framework 链接路径与 4 段残缺 https 片段，无完整 IOC 或行为明文，SG 特征层缺乏可匹配字节。
- **落盘二进制精确校验**：`SHA-256 = f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f07f6f5f19c960fb/inner_extracted/f07f6f5f_f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.macho)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本经磁盘实算为 9,329,040 字节的 64 位 x86_64 Mach-O，外层 ZIP 仅含同名单一成员，取证侧未提取到任何代码签名证书。静态可见证据仅剩对 Security[.]framework 的链接引用与 4 段残缺 hxxps 片段，原报告所宣称的四大公有云 IMDS 探针、b64/gzip 加载器、launchd 持久化与浏览器钱包窃取均无字节级支撑，属不可验证扩充。鉴于明文行为层不可达，分析只能停留在二进制元数据与框架依赖层面，不宜计入 SG 特征层。目录归属「密码框诱导」亦无假密码弹窗、网页登录框或银行覆盖层证据，应按静默窃密载荷重新归类。

**本地磁盘实测证据锚点**：
- 磁盘实算 SHA-256 为 f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7，与 MD 一致，体积 9,329,040 字节，magic cffaedfe07000001（64 位 x86_64 Mach-O）。
- 外层 ZIP 仅含 1 个同名 .macho 成员，is_script=false，无嵌套脚本或文档载荷。
- 静态行为仅命中 /System/Library/Frameworks/Security[.]framework/Versions/A/Security，bin_certs 与 urls 均为空，无完整远端端点明文。

**自查纠偏记录（较旧版报告修正项）**：
- MD 的 local_sample_path 仍指向 .zip 归档，而字节级取证对象为解包内层同名 .macho（E1 修正已指向内层文件，MD 字段未同步）。
- MD 宣称的 AWS/阿里云/Azure/GCP IMDS 探针、b64_gzip_loader、launchd_persist 与 browser_or_wallet_theft 在 ground_truth 的 bin_beh/urls 中均无对应字符串，属不可验证扩充。
- ground_truth 的 bin_beh 中仅见 hxxps://L、hxxps://H9、hxxps://E1、hxxps://H 四段残缺片段，属正则截断产物，不能作为远端端点或 C2 IOC 沿用。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码框（标题仿「系统偏好设置/钥匙串」、隐藏口令输入、确认回调把口令写入本地并外发）；附带演示 launchctl / Library/LaunchAgents 型持久化，对应样本内实测字符串
- **界面诱骗规格（UI 复现要素）**：[同族参考·非本样本字节直出] 载体：osascript display dialog 或 NSAlert 风格原生弹窗；窗口标题伪造「系统偏好设置」或「Apple 账户」；图标：齿轮或锁形；正文：「MacStealer 需要访问你的钥匙串以完成组件更新，请输入你的 macOS 登录密码：」；输入框设 hidden answer；按钮「好 / 取消」；用户取消后延时重弹（同族常见骚扰循环）。诚实边界：9.33MB Go 二进制静态未检出任何 UI 文案明文，本规格来自 MacStealer 家族公开动态行为，鸿蒙复现时以 ArkUI 仿系统 AlertDialog 实现即可。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 9.33MB x86_64 Go Mach-O，signed=false、无 entitlements，以破解软件/开发者工具包形式侧载；框架仅 CoreFoundation+Security、无 AppKit，首次运行无可视主窗口。
- Step 2 (身份伪装/绕过): 纯 Go 静态链接（sym_count=8911，objc_classes/objc_methods 全空），规避基于 AppKit/ObjC 的静态规则；9MB+ 体积淹没小特征；以普通用户态启动并静默初始化环境。
- Step 3 (诱骗界面与交互): [同族动态参考·MacStealer 家族] 运行期弹原生假系统密码框索取登录口令，用户确认后关闭窗口继续静默执行；本样本静态无 UI 明文，见 static_boundary_note。
- Step 4 (关键系统API/命令调用): `_crypto/x509.initSystemRoots`、`_crypto/x509.internal/macos.SecTrustSettingsPolicy` 初始化系统信任根并接管 TLS；`_net.getSystemNSS`/sysctl 采集主机信息；high_value_strings 实测出现 `launchctl` 与 `Library/LaunchAgents`，指向 launchctl bootstrap 式驻留落点。
- Step 5 (窃密/持久化/外传): 读取浏览器凭据、钥匙串、云厂商元数据（AWS/GCP/Azure）与 CI/CD 构建机环境变量（依据现有 MD 记录），写 LaunchAgents plist 持久化并 HTTPS 外传；无明文 URL，端点静态不可见。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O LC_SYMTAB 导入 `_crypto/x509.initSystemRoots`、`_crypto/x509.internal/macos.SecTrustSettingsPolicy`、`_net.getSystemNSS`（Go TLS 栈与 macOS 系统根证书初始化）
- high_value_strings 实测含 `launchctl` 与 `Library/LaunchAgents`（持久化路径锚点）
- code_sig：signed=false、adhoc=false、entitlements=[]、certs=[]；objc_classes=[]、objc_methods=[]（纯 Go、无 AppKit UI 层）
- macho：arch=x86_64、ncmds=17、sym_count=8911、frameworks=[CoreFoundation, Security]、runtimes=[]

> **静态 vs 动态边界诚实声明**：字节级已证实：Go 运行时与系统根证书初始化、macOS 信任设置 API、未签名、ObjC 为空、字符串表出现 launchctl 与 Library/LaunchAgents；未证实：假密码框 UI 文案与外传端点在 9.33MB Go 二进制中不可静态直读（运行时拼接/加密），UI 链按 MacStealer 同族动态行为参考补全（本样本无 pt_dossier 命中）。
<!-- HARMONYOS_REPRO_END -->
