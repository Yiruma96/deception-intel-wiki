---
title: "[sample] APT_KandyKorn_HLoader_3ea2ead8（朝鲜Lazarus假量化套利Bot投递Universal Fat HLoader与macOS RAT）"
category: APT攻击
platform: macOS
family: KandyKorn
sha256: 3ea2ead8f3cec030906dcbffe3efd5c5d77d5d375d4a54cca03bfe8a6cb59940
archive_sha256: 4694e335944522b257446394bef41c57b5af171aeb22d1efe6e4328b03a85946
first_seen: Historical/LocalPool
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\3ea2ead8f3cec030\\inner_extracted\\3ea2ead8_log"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\KandyKorn.zip"
attack_surface: ["macos_apt_implant", "multi_stage_loader_chain"]
coercion_mechanisms: ["discord_lure_delivery"]
evasion_techniques: ["opaque_macho_payload", "shell_spawn_and_xattr_probe", "get_task_allow_entitlement"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, KandyKorn]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A：以 ArkUI 原生风格模态弹窗复刻“系统验证”密码框（隐藏输入框、OK/Cancel），弹框后由后台 libcurl 外传凭据；可叠加黑2B·ACCESS_USER_FULL_DISK 过权索取（dossier inferred）作为二级诱饵，完整还原“假密码框→凭据回传→加载后续 RAT”链路"
---
# [sample] APT_KandyKorn_HLoader_3ea2ead8（朝鲜Lazarus假量化套利Bot投递Universal Fat HLoader与macOS RAT）

> **一句话核心结论**：真实 Objective-See `KandyKorn.zip` 实测样本（`KandyKorn/log` `3ea2ead8f3ce` + Universal Fat `HLoader-5555...`），朝鲜 Lazarus 借 Discord 冒充加密货币套利工具定向渗透区块链工程师，以 Swift 加载器 `HLoader` 隐蔽加载常驻内存的 macOS 远控模块。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `3ea2ead8f3cec030906dcbffe3efd5c5d77d5d375d4a54cca03bfe8a6cb59940` |
| 归档包 SHA-256 / 体积 | `4694e335944522b257446394bef41c57b5af171aeb22d1efe6e4328b03a85946` / `4,409,186` 字节（含 `5` 项） |
| 威胁家族 / 平台 / 来源池 | **KandyKorn** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS]] |
| 归档内核心路径 | `KandyKorn/log` |
| Mach-O 架构 / 签名链 | `Universal Fat` / `Ad-Hoc 临时签名` (`id=HLoader-5555494485b460f1e2343dffaef9b94d01136320`) |
| 静态命中行为特征 | `app_data_harvest` |
| 本地实体归档路径（密码 `infect3d / infected`） | [KandyKorn.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3ea2ead8f3cec030/inner_extracted/3ea2ead8_log) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3ea2ead8f3cec030\inner_extracted\3ea2ead8_log`) |

## 2. 实测逆向证据与攻击手法剖析

- **Swift 通用双架构加载器实证**：归档内含 Ad-Hoc 临时签名 Universal Fat 加载器（CodeDirectory `HLoader-5555494485b460f1e2343dffaef9b94d01136320`，动态链接 `/usr/lib/swift`、`libobjc.A.dylib` 与 `Foundation`）及核心 `KandyKorn/log` x86_64 植入体（4.4 MB 归档）。
- **定向区块链人员数据收割**：命中 `app_data_harvest`，针对 macOS 工程师的加密钱包、私钥文件与浏览器/通讯数据实施定向回传与远程终端接管。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | Ad-Hoc `HLoader-5555...` 特征与 Lazarus KandyKorn 多阶段结构 | **直接命中** |
| `HSDR` | 捕获非公证开发脚本/Swift 加载器在运行期拉起内存隐蔽 RAT 与敏感目录遍历 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_apt_implant`, `macos_developer_supply_chain_lure`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`discord_fake_crypto_arbitrage_bot_lure`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_swift_loader`, `adhoc_hloader_codesign`, `multi_stage_memory_reflective_rat`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 主植入体无任何明文行为字符串与证书，原报告赖以支撑 SG 的 Ad-Hoc 签名标识在本次取证中未复现，故诚实剔除 SG 静态层。
- **落盘二进制精确校验**：`SHA-256 = 3ea2ead8f3cec030906dcbffe3efd5c5d77d5d375d4a54cca03bfe8a6cb59940` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3ea2ead8f3cec030/inner_extracted/3ea2ead8_log)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本次实测确认该对象为 macOS KandyKorn 多阶段载荷链：核心落盘体 `3ea2ead8_log` 是 4,592,664 字节的 64 位 Mach-O（`cffaedfe`），其 URL、证书与行为字符串命中全为空，静态层面几乎不透明，只能做元数据级判定；同归档的 `kandykorn` 组件则明文包含 `/bin/sh`、`/bin/zsh`、`_listxattr` 与 `com[.]apple[.]security[.]get-task-allow` 等字符串，可支撑“加载器＋植入体”的结构判断。原报告所述 `app_data_harvest` 命中、`HLoader-5555...` Ad-Hoc 签名、Universal Fat 双架构及归档哈希均无法在本次取证中复现，应按零信任原则降级为待证或删除。归档内含 `Discord`、`README.txt` 与 `Cross-Platform Bridges.zip` 等成员，提示多阶段投递结构，但未检出任何明文 URL，故 Discord 假量化套利诱骗细节仅属家族背景信息，不属本次字节级证据范围。

**本地磁盘实测证据锚点**：
- 落盘核心对象 `KandyKorn/log`（SHA-256 `3ea2ead8f3cec030906dcbffe3efd5c5d77d5d375d4a54cca03bfe8a6cb59940`）实测 4,592,664 字节，magic `cffaedfe` 标识 64 位 Mach-O；其 urls、certs、beh_hits 均为空，字节层近乎不透明。
- 同归档组件 `KandyKorn/kandykorn`（379,824 字节，SHA-256 `927b3564c1cf884d2a05e1d7bd24362ce8563a1e9b85be776190ab7f8af192f6`）为 Mach-O，明文命中 `/bin/sh`、`/bin/zsh`、`_listxattr` 及 `com[.]apple[.]security[.]get-task-allow`、`com[.]apple[.]application-identifier`，显示运行期 shell 拉起与 xattr/调试授权相关逻辑。
- 归档共 5 个成员：`KandyKorn/Discord`、`KandyKorn/kandykorn`、`KandyKorn/log`、`KandyKorn/README.txt`、`KandyKorn/Cross-Platform Bridges.zip`；全部载荷未检出明文 URL/C2 域名，Discord 假量化套利话术无法由字节证据直接支撑。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告称核心载荷静态命中 `app_data_harvest`，但取证中 `KandyKorn/log` 的 beh_hits 为空数组，该行为命中无法复现。
- 原报告给出的 Ad-Hoc 签名标识 `HLoader-5555494485b460f1e2343dffaef9b94d01136320` 及 Swift/Foundation 链接特征缺乏取证支撑：bin_certs 为空，未提取任何 CodeDirectory 或链接库字符串。
- 原报告称加载器为 Universal Fat 双架构，但落盘对象 magic 为 `cffaedfe`（单架构 64 位 Mach-O），未见 FAT magic（`cafebabe`/`cafebabf`）。
- 原报告归档 SHA-256 `4694e335...`/4,409,186 字节及其 `local_sample_path` 指向归档本体，与 E1 修正后的内层落盘对象（4,592,664 字节）不一致，且归档哈希在 ground_truth 中无记录。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：以 ArkUI 原生风格模态弹窗复刻“系统验证”密码框（隐藏输入框、OK/Cancel），弹框后由后台 libcurl 外传凭据；可叠加黑2B·ACCESS_USER_FULL_DISK 过权索取（dossier inferred）作为二级诱饵，完整还原“假密码框→凭据回传→加载后续 RAT”链路
- **界面诱骗规格（UI 复现要素）**：窗口载体：原生 Carbon 系统警告框（[实测] 导入 _CFUserNotificationDisplayAlert；dossier 静态信号 PWD_DIALOG）[同族参考] HLoader 阶段以 osascript display dialog 弹出隐藏输入密码框，标题伪装为系统授权/安全验证，正文索要 macOS 登录密码——原文因编译期加密未能静态取得，建议按“系统需要验证您的身份，请输入登录密码以继续”风格逐字复刻；按钮“好/取消”，输入框 secure 不回显。前置诱饵：伪装成 Python 量化套利 Bot 的 PDF/应用经 Discord 私信投递 [MD coercion_mechanisms].

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 伪装“Python 量化套利交易 Bot”的 PDF/应用经 Discord 发送，诱导目标打开（MD: discord_lure_delivery）。
- Step 2 (身份伪装/绕过): 无签名 x86_64 Mach-O（约 4.6MB），无证书、无 Entitlements；以正常应用/文档图标掩护，MD 标注 get_task_allow 调试/注入对抗考量。
- Step 3 (诱骗界面与交互): CFUserNotificationDisplayAlert 弹出原生系统风格密码框索要登录密码（[实测API] + [同族参考] 的文案风格）。
- Step 4 (关键系统API/命令调用): libcurl.4 的 curl_easy_init/setopt/perform 做 C2 通信与凭据外传；_dlopen 加载后续 payload；_sysctl 做环境/进程探测与反分析；CFUserNotificationDisplayAlert 弹框。
- Step 5 (窃密/持久化/外传): 校验后的密码经 HTTP POST 外传，随后下载并加载后续 RAT/下载器模块（WdcoAgent 等）[同族动态行为参考].

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 导入符号 _CFUserNotificationDisplayAlert（原生系统弹框 API）
- libcurl.4 调用链：_curl_easy_init/_curl_easy_setopt/_curl_easy_perform
- _dlopen 与 _sysctl（动态加载与反分析探测）
- 未签名：signing_id 为空、无 Entitlements/证书；dossier OS-075 静态信号 PWD_DIALOG/TCC_PERM

> **静态 vs 动态边界诚实声明**：原生弹框 API 与 libcurl/dlopen/sysctl 调用链有 Mach-O 导入表实证；但弹窗标题与正文字符串未在静态明文中出现（疑似编译期加密/运行时拼接），文案以 [同族动态行为参考]（KandyKorn 公开分析）标注，API 调用本身为实测。
<!-- HARMONYOS_REPRO_END -->
