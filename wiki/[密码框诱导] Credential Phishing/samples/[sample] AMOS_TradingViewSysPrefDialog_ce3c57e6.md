---
title: "[sample] AMOS_TradingViewSysPrefDialog_ce3c57e6（实测二进制直出Trading View假System Preferences密码弹窗AppleScript全文）"
category: 密码框诱导
platform: macOS
family: AtomicStealer
sha256: ce3c57e6c025911a916a61a716ff32f2699f3e3a84eb0ebbe892a5d4b8fb9c7a
archive_sha256: 957a4433d057ddfac7861e2fdedde7bcffdc8e2d887720528ce6bf8a1c0a644d
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ce3c57e6c025911a\\inner_extracted\\ce3c57e6_Trading View"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\AtomicStealer.zip"
attack_surface: ["macos_fake_system_password_dialog", "keychain_and_browser_credential_harvest", "crypto_wallet_data_theft"]
coercion_mechanisms: ["fake_tradingview_app_lure", "system_preferences_password_lure"]
evasion_techniques: ["universal_fat_binary", "runtime_osascript_dialog_construction", "live_dscl_password_validation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, AtomicStealer]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
deception_subtype: ui_fake_password_modal
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假系统密码框：CustomDialog 标题冒充「System Preferences」、TradingView 图标、hidden answer 输入与循环校验；对应二进制内 NSTask→osascript 构造路径，后台钥匙串/浏览器目录遍历对应窃密链。"
---
# [sample] AMOS_TradingViewSysPrefDialog_ce3c57e6（实测二进制直出Trading View假System Preferences密码弹窗AppleScript全文）

> **一句话核心结论**：真实 Objective-See `AtomicStealer.zip` 实测二进制（`Trading View`，`ce3c57e6c025`），静态直接提取出完整伪造 AppleScript 弹窗原文 `display dialog "macOS needs to access System settings..." with title "System Preferences" with icon file "System:Library:CoreServices:..."`，叠加 `dscl` 验密、钥匙串与钱包收割六大特征。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `ce3c57e6c025911a916a61a716ff32f2699f3e3a84eb0ebbe892a5d4b8fb9c7a` |
| 归档包 SHA-256 / 体积 | `957a4433d057ddfac7861e2fdedde7bcffdc8e2d887720528ce6bf8a1c0a644d` / `10,231,087` 字节（含 `5` 项） |
| 威胁家族 / 平台 / 来源池 | **AtomicStealer** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |
| 归档内核心路径 | `AtomicStealer/Trading View` |
| Mach-O 架构 / 签名链 | `Universal Fat` / `Ad-Hoc 临时签名` (`id=huy-55554944ea13e6c02eaf3a6ca71dc5742a9f368b`) |
| 静态命中行为特征 | `app_data_harvest, browser_or_wallet_theft, dscl_pwd_verify, keychain_theft, osascript, osascript_hidden_pwd_dialog` |
| 本地实体归档路径（密码 `infect3d`） | [AtomicStealer.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ce3c57e6c025911a/inner_extracted/ce3c57e6_Trading View) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ce3c57e6c025911a\inner_extracted\ce3c57e6_Trading View`) |

## 2. 实测逆向证据与攻击手法剖析

- **像素级假系统偏好设置弹窗铁证**：Universal Fat 二进制（Ad-Hoc `huy-5555...`）明文包含完整伪造弹窗参数：调用系统原生图标 `System:Library:CoreServices:...`、标题强设为 `"System Preferences"`、正文谎称 `"macOS needs to access System settings..."` 并附 `password-entered` 状态校验。
- **六维窃密行为全命中**：同步命中 `osascript_hidden_pwd_dialog`、`dscl_pwd_verify`、`keychain_theft`、`browser_or_wallet_theft` 与 `app_data_harvest`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_fake_password_dialog`, `macos_keychain_theft`, `macos_browser_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_tradingview_app_lure`, `fake_system_preferences_icon_pwd_dialog`, `live_dscl_password_verification`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_adhoc_huy`, `osascript_hidden_answer_loop`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — Universal Fat Mach-O 明文串含 osascript display dialog、dscl 验密、login.keychain 路径与钱包名，SG 可静态命中，故保留；该载荷无 Web 页面，不纳入 page-tagger。
- **落盘二进制精确校验**：`SHA-256 = ce3c57e6c025911a916a61a716ff32f2699f3e3a84eb0ebbe892a5d4b8fb9c7a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ce3c57e6c025911a/inner_extracted/ce3c57e6_Trading View)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本为 790,688 字节 Universal Fat Mach-O（magic cafebabe00000002），字节级字符串证实其通过 osascript 构造「macOS needs to access System settings」伪系统设置密码弹窗，并以 dscl -authonly 活体验密、读取 login.keychain 与 Chrome 凭据、收割多款钱包及 Firefox 配置。原 MD 宣称的完整弹窗标题/图标原文与 Ad-Hoc 签名标识未在 ground_truth 中出现（bin_certs 为空），只能确认截断前缀；未提取到 C2 URL。静态分析边界为字符串行为层，未覆盖运行时载荷与网络回传验证。

**本地磁盘实测证据锚点**：
- 实测 790,688 字节 Mach-O Universal Fat（magic cafebabe00000002），字节中含 osascript 调用及「macOS needs to access System settings %s」字符串前缀，伪造系统设置密码弹窗成立。
- `dscl /Local/Default -authonly`、`/Library/Keychains/login[.]keychain-db`、`security ... find-generic-password -ga 'Chrome'` 证实活体验密与钥匙串/Chrome 凭据窃取。
- MetaMask、CardWallet、TronWallet、Binance Chain Wallet、Math Wallet、Coinbase Wallet、Ronin Wallet 等钱包名及 Firefox `Profiles` 路径证实浏览器/钱包数据收割。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 宣称直出完整弹窗原文含 `with title "System Preferences"` 与图标路径，ground_truth 仅见「macOS needs to access System settings %s」前缀，完整标题与图标未获字节级验证。
- 原 MD 宣称 Ad-Hoc 签名 `id=huy-55554944…`，ground_truth 的 `bin_certs` 为空，签名身份未获字节级验证。
- 原 MD 的 `local_sample_path` 仍指向 AtomicStealer.zip 归档，未采用 E1 修正后的解包内 `Trading View` 实体；归档级 SHA-256/体积亦未在 ground_truth 中复算。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码框：CustomDialog 标题冒充「System Preferences」、TradingView 图标、hidden answer 输入与循环校验；对应二进制内 NSTask→osascript 构造路径，后台钥匙串/浏览器目录遍历对应窃密链。
- **界面诱骗规格（UI 复现要素）**：窗口载体：790KB x86_64 Mach-O（AppKit+Swift）运行后经 NSTask 调 osascript 弹出原生 AppleScript 对话框[实测符号]；标题伪装「System Preferences」，正文以「TradingView 需要修改系统设置/安装助手，请输入本机密码」为由索要管理员密码[同族参考措辞]；输入框 hidden answer，按钮仅「好」，取消被移除或重弹，密码错误循环直至通过；图标使用系统 note/caution 与 TradingView 应用图标。MD 标题称该 AppleScript 全文为二进制直出，但 deep_gt 节选未展开 high_value_strings，逐字英文请以样本内字符串为准，此处不代拟。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 790KB x86_64 Mach-O 伪装 TradingView 应用（ObjectiveSee 档案），经假下载页/DMG 或广告诱导用户运行[MD+档案]。
- Step 2 (身份伪装/绕过): AppKit/Swift 应用外壳降低怀疑；运行后不直接弹窗，而由 NSTask 调 osascript 构造 AppleScript 对话框，标题冒充系统设置[实测符号+MD]。
- Step 3 (诱骗界面与交互): 假 System Preferences 密码框以 hidden answer 索要管理员密码，取消被剥离或循环重弹，密码错误继续弹出直至通过[MD+同族参考]。
- Step 4 (关键系统API/命令): NSTask 执行 osascript/shell；keychain() 读取钥匙串；systeminfo() 采集主机指纹；recursive_directory_iterator 递归遍历 Chrome/Safari/钱包目录[实测符号]。
- Step 5 (窃密/持久化/外传): 打包钥匙串、浏览器 Cookie/凭据与加密钱包，压缩后 HTTP 外传 C2；节选未含 URL/域名，端点按 AtomicStealer 同族参考。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- `_OBJC_CLASS_$_NSTask`：调用 osascript/shell 的进程执行入口
- `__Z8keychainv`：钥匙串读取函数
- `__Z10systeminfov`：主机指纹采集函数
- `__ZNSt3__14__fs10filesystem28recursive_directory_iterator...`：递归遍历浏览器/钱包目录

> **静态 vs 动态边界诚实声明**：Mach-O 符号表直接证实 NSTask、keychain()、systeminfo() 与 recursive_directory_iterator 等执行/窃密能力；MD 标题称 TradingView 假 System Preferences 的 AppleScript 全文为二进制直出，但 deep_gt 节选未展开 high_value_strings，逐字文案与外传端点以样本字符串/同族参考为准。
<!-- HARMONYOS_REPRO_END -->
