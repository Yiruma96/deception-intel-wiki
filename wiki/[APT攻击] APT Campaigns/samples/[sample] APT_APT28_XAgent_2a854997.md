---
title: "[sample] APT_APT28_XAgent_2a854997（APT28 macOS间谍框架六维能力全开：TCC+辅助功能+截屏+Firefox密码SQL+仿苹果C2）"
category: APT攻击
platform: macOS
family: XAgent
sha256: 2a854997a44f4ba7e307d408ea2d9c1d84dde035c5dab830689aa45c5b5746ea
archive_sha256: 50c52228d058ae32a288180030c5ab7e0f676ef06095adb32f3674829d33cced
first_seen: Historical/LocalPool
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT28 XAgent macOS跨平台间谍木马窃取Firefox密码与TCC监控.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2a854997a44f4ba7\\inner_extracted\\2a854997_XAgent"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Xagent.zip"
attack_surface: ["macos_apt_implant", "firefox_credential_theft", "typosquat_c2_infrastructure"]
coercion_mechanisms: ["apt28_targeted_campaign_delivery"]
evasion_techniques: ["apple_typosquat_c2_domains", "randomized_path_and_symbol_names", "shell_execution_via_bin_sh"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, XAgent]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT28 XAgent macOS跨平台间谍木马窃取Firefox密码与TCC监控.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为2C·过权索取键盘监听"
harmony_demo_mapping: "黑2C 键盘监听（ohos.permission.HOOK_KEY_EVENT）为主；叠加黑2A 屏幕录制（ohos.permission.CUSTOM_SCREEN_RECORDING）与黑4 CONTROL_DEVICE 级联（对应 root 授权与远程文件控制）"
---
# [sample] APT_APT28_XAgent_2a854997（APT28 macOS间谍框架六维能力全开：TCC+辅助功能+截屏+Firefox密码SQL+仿苹果C2）

> **一句话核心结论**：真实 Objective-See `Xagent.zip` 实测 APT28 macOS 间谍木马（`2a854997a44f`，116 KB），一次命中六大高危能力面：辅助功能 API、TCC 数据库探测、提权接口、截屏/击键监听、直查 `moz_logins` 窃取 Firefox 密码，并以 `apple-iclods[.]org` 等仿冒苹果域名隐蔽回传。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `2a854997a44f4ba7e307d408ea2d9c1d84dde035c5dab830689aa45c5b5746ea` |
| 归档包 SHA-256 / 体积 | `50c52228d058ae32a288180030c5ab7e0f676ef06095adb32f3674829d33cced` / `116,784` 字节（含 `2` 项） |
| 威胁家族 / 平台 / 来源池 | **XAgent** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] APT28 XAgent macOS跨平台间谍木马窃取Firefox密码与TCC监控]] |
| 归档内核心路径 | `XAgent/XAgent` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `a11y_ax_api, app_data_harvest, auth_exec_privs, browser_or_wallet_theft, screen_or_key_capture, tcc_db_access` |
| 本地实体归档路径（密码 `infect3d / infected`） | [Xagent.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2a854997a44f4ba7/inner_extracted/2a854997_XAgent) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2a854997a44f4ba7\inner_extracted\2a854997_XAgent`) |

## 2. 实测逆向证据与攻击手法剖析

- **六大监控能力实证**：无签名 x86_64 Mach-O 同时触发 `a11y_ax_api`、`tcc_db_access`、`auth_exec_privs`、`screen_or_key_capture`、`browser_or_wallet_theft` 与 `app_data_harvest`。
- **定向 Firefox 密码库 SQL 实证**：静态提取出完整增量抽取语句 `Password FROM moz_logins WHERE timePasswordChanged/1000 BETWEEN ? AND ?`，精准窃取指定时间窗内变更的网页登录口令。
- **仿冒苹果官方 C2 集群**：内置多组形似苹果基础设施的 C2 地址 `apple-iclods[.]org`、`apple-checker[.]org`、`apple-search[.]info` 及裸 IP `23[.]227[.]196[.]215`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 未签名 Mach-O 同时含 `moz_logins` 窃密 SQL、`TCC.db`、辅助功能 API 及 `apple-iclods[.]org` 仿冒域名 | **直接命中** |
| `HSDR` | 监测非浏览器进程查询 Firefox 密码库、探测 TCC 权限表并持续截屏外联仿冒域 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_apt_implant`, `macos_tcc_a11y_abuse`, `macos_browser_credential_theft`, `macos_screen_capture`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`apt28_komplex_pdf_dropper_chain`
- **对抗规避手法（`evasion_techniques`）**：`apple_typosquat_c2_domains`, `direct_sqlite_moz_logins_query`, `tcc_database_probing`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 无签名 x86_64 Mach-O 内明文保留 `getFirefoxPassword`、Firefox 配置路径与多个仿冒苹果 C2 域名，静态字符串层可稳定命中，故保留 SG；但原报告所述 TCC/辅助功能/截屏特征在真实字节中不可见。
- **落盘二进制精确校验**：`SHA-256 = 2a854997a44f4ba7e307d408ea2d9c1d84dde035c5dab830689aa45c5b5746ea` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2a854997a44f4ba7/inner_extracted/2a854997_XAgent)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本地实测 `2a854997_XAgent` 为无签名 x86_64 Mach-O（385,068 字节），zip 内仅含 `XAgent/readme.txt` 与 `XAgent/XAgent` 两个成员；readme 明确指向 Bitdefender 2017 年 APT28 XAgent 分析，属真实在野 APT 植入体而非误报。二进制字节级证实 Firefox 密码窃取模块符号与源码路径、四组仿冒苹果域名加裸 IP 的 C2 集群，以及随机路径/符号名生成与 /bin/sh 调用。原报告宣称的 TCC 数据库探测、辅助功能 API、截屏/击键监听与 moz_logins SQL 在真实字节中均无对应证据，且体积与归档哈希口径失真，应重写证据链而非延续既有六维能力叙述。

**本地磁盘实测证据锚点**：
- Mach-O（magic `cffaedfe`，x86_64）中实测保留开发者源码路径 `/Users/kazak/Desktop/Project/XAgentOSX/XAgentOSX/Source/Modules/PasswordFirefox/` 及 `-[Password getFirefoxPassword]`、`getFirefoxPassword` 符号，证实 Firefox 密码窃取模块。
- 实测四个仿冒苹果域名 hxxp://apple-iclods[.]org/、hxxp://apple-checker[.]org/、hxxp://apple-search[.]info、hxxp://apple-uptoday[.]org/ 以及裸 IP hxxp://23[.]227[.]196[.]215/。
- 实测 `+[Launcher generateRandomPathAndName]`、`-[HTTPChannel createRandomSymbols:]` 与 `/bin/sh` 引用，表明随机化落盘与 Shell 命令执行能力。

**自查纠偏记录（较旧版报告修正项）**：
- 体积口径错误：原 MD 称归档 116,784 字节 / 116 KB，实测内层 Mach-O 为 385,068 字节（约 376 KB）。
- 归档 SHA-256 `50c52228...` 未在 ground_truth 中出现，实测文件哈希为 `2a854997...`；且原 local_sample_path 指向 zip 归档而非 E1 修正后的已解包内层路径。
- 原 MD 声称的 `a11y_ax_api`、`tcc_db_access`、`auth_exec_privs`、`screen_or_key_capture`、`app_data_harvest` 六维能力标签在真实字节行为命中中均不存在，实测仅有 Firefox 密码窃取、Security.framework 引用、writeToFile 与 /bin/sh。
- 原 MD 引用的 `Password FROM moz_logins WHERE timePasswordChanged/1000 BETWEEN ? AND ?` SQL 语句未出现在 ground_truth 字符串中，仅有 `getFirefoxPassword` 方法与 PasswordFirefox 模块路径可证。
- 原 MD 标注的 `infect3d / infected` 压缩包口令未在 ground_truth 中体现。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2C·过权索取键盘监听`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑2C 键盘监听（ohos.permission.HOOK_KEY_EVENT）为主；叠加黑2A 屏幕录制（ohos.permission.CUSTOM_SCREEN_RECORDING）与黑4 CONTROL_DEVICE 级联（对应 root 授权与远程文件控制）
- **界面诱骗规格（UI 复现要素）**：没有自绘诱骗界面。[实测字节] 首次运行时通过 AXIsProcessTrustedWithOptions 触发系统『辅助功能』授权提示，Keylogger 类将自身加入辅助功能列表，用户需在系统设置中手动勾选；AuthorizationExecuteWithPrivileges 可能触发真实系统管理员密码框（非伪造）。无自定义标题/文案/按钮；投递诱饵邮件与文档文案静态不可见，属同族参考

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): APT28 定向鱼叉邮件投递 XAgent 植入体（目标为外交/社会活动人士）；本 deep_gt 仅覆盖植入体本体，投递载体与邮件原文不可见
- Step 2 (身份伪装/绕过): 植入体无可见签名信息，常驻后通过 _NSWorkspaceDidActivateApplicationNotification 监听前台应用切换，针对浏览器/文档类目标触发采集
- Step 3 (诱骗界面与交互): 仅请求真实系统辅助功能授权（AXIsProcessTrustedWithOptions），无假密码框；用户授权后全程静默，无可见窗口
- Step 4 (关键系统API/命令调用): CGEventTapCreate/CGEventTapEnable 全局键盘监听，CGDisplayCreateImage 截屏，AuthorizationExecuteWithPrivileges 提权，sqlite3_* 读取 Firefox 密码库，NSTask/popen 执行命令
- Step 5 (窃密/持久化/外传): FileSystem 模块提供远程文件上传/下载/删除/执行，Password/ScreenShot 类回收凭据与屏幕，经仿 Apple 域名 C2 外传（域名本批 deep_gt 未给出，属同族参考）

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- _CGEventTapCreate / _CGEventTapEnable 与 -[Keylogger setAccessibilityApplication]（全局键盘监听与辅助功能自注册）
- _AXIsProcessTrustedWithOptions（辅助功能信任检查）与 _AuthorizationExecuteWithPrivileges（管理员权限执行）
- _CGDisplayCreateImage（屏幕截图）与 _sqlite3_bind_int/_sqlite3_close（Firefox 密码库读取）
- ObjC 类 Keylogger/ScreenShot/Password，源码路径 /Users/kazak/Desktop/Project/XAgentOSX/XAgentOSX/Source/Modules/FileSystem/（开发者路径未剥离）

> **静态 vs 动态边界诚实声明**：键盘监听、截屏、辅助功能、管理员授权与远程文件管理均由导入符号/ObjC 方法名直接证实；本批 deep_gt 节选在中途截断，urls/code_sig/high_value_strings 未完整给出，C2 仿冒域名、投递邮件与持久化落地路径按公开 APT28 XAgent 报告标注同族参考。
<!-- HARMONYOS_REPRO_END -->
