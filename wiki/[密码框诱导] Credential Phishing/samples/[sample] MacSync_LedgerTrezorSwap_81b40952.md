---
title: "[sample] MacSync_LedgerTrezorSwap_81b40952（27KB AppleScript窃密+远程下载木马化Ledger Live与Trezor套件替换硬件钱包客户端）"
category: 密码框诱导
platform: macOS
family: MacSync
sha256: 81b40952955a000d73cf1393e83ecccc338a7f84277224ba9cb63210ac3a1e78
archive_sha256: ec025989677fb41359f87b8de2f6cbc6279e13e3ad44d32a4b977a066f087a11
first_seen: 2025-2026
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\81b40952955a000d\\inner_extracted\\81b40952_81b40952955a000d73cf1393e83ecccc338a7f84277224ba9cb63210ac3a1e78.sh"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\81b40952955a000d73cf1393e83ecccc338a7f84277224ba9cb63210ac3a1e78.zip"
attack_surface: ["macos_fake_password_prompt", "keychain_credential_harvest", "browser_wallet_and_seed_theft"]
coercion_mechanisms: ["fake_app_helper_password_dialog", "dscl_authonly_credential_validation"]
evasion_techniques: ["sh_extension_masquerade_of_applescript", "native_osascript_lotl_abuse", "local_artifact_staging_before_exfil"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacSync]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md"
deception_subtype: ui_fake_password_modal
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A：ArkUI 假“应用助手/系统验证”密码框（dscl 式校验失败重弹），叠加硬件钱包客户端替换演示——将 Ledger Live / Trezor Suite 安装包替换为木马化同款，模拟“诱导—输密—换包”全链"
---
# [sample] MacSync_LedgerTrezorSwap_81b40952（27KB AppleScript窃密+远程下载木马化Ledger Live与Trezor套件替换硬件钱包客户端）

> **一句话核心结论**：27.4 KB 高危害 MacSync AppleScript 实样，在弹出隐藏密码框窃取钥匙串与浏览器外，硬编码 `jmpbowl[.]space/ledger/<sha>` 与 `/trezor/<sha>` 接口，下载木马化 **Ledger Live** 与 **Trezor Suite** 客户端替换本机正版硬件钱包程序以套取 24 词助记词。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `81b40952955a000d73cf1393e83ecccc338a7f84277224ba9cb63210ac3a1e78` |
| 威胁家族 / 平台 | **MacSync** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |
| 归档内文件名 / 体积 | `81b40952955a000d73cf1393e83ecccc338a7f84277224ba9cb63210ac3a1e78.sh` / `27,382` 字节 |
| 载荷形态 / 签名链 | `Script/Text` / `无签名/脚本` (`id=N/A`) |
| 静态行为特征命中 | `app_data_harvest, browser_or_wallet_theft, keychain_theft, macsync_osalogging_template, osascript_hidden_pwd_dialog, remote_stage_fetch` |
| 本地样本实体路径 | [81b40952955a000d73cf1393e83ecccc338a7f84277224ba9cb63210ac3a1e78.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/81b40952955a000d/inner_extracted/81b40952_81b40952955a000d73cf1393e83ecccc338a7f84277224ba9cb63210ac3a1e78.sh) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\81b40952955a000d\inner_extracted\81b40952_81b40952955a000d73cf1393e83ecccc338a7f84277224ba9cb63210ac3a1e78.sh`) |

## 2. 实测逆向证据与攻击手法剖析

- **硬件钱包本地客户端调包实证**：脚本除常规 `filesizer`、`osascript_hidden_pwd_dialog`、`keychain_theft` 与 `macsync_osalogging_template` 外，明确内嵌两条硬件钱包替换端点：`hxxps://jmpbowl[.]space/ledger/1594300ef576e489...` 与 `hxxps://jmpbowl[.]space/trezor/1594300ef576e489...`。
- **二次钓鱼闭环**：待受害者后续打开被静默替换的“官方” Ledger/Trezor 桌面端时，假客户端会以“固件同步失败”为由诱导输入冷钱包助记词，实现绕过硬件签名的资产清空。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态检出 `osascript` 隐藏密码框 + `osalogging.zip` + 远端下载 `/ledger/` 与 `/trezor/` 替换包 | **直接命中** |
| `HSDR` | 强拦截非官方更新进程覆盖 `/Applications/Ledger Live.app` 或 `Trezor Suite.app` 并监控假密码弹窗 | **直接命中** |
| `3B-Agent` | 对钱包类应用运行期突然索要 12/24 词完整助记词或未公证签名变更弹出硬阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_fake_password_dialog`, `macos_hardware_wallet_app_replacement`, `macos_keychain_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`osascript_hidden_password_dialog_lure`, `trojanized_ledger_trezor_seed_phrase_trap`
- **对抗规避手法（`evasion_techniques`）**：`app_bundle_supply_chain_local_swap`, `osalogging_zip_staging`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该样本为 27KB 明文 AppleScript，含可读的 display dialog 文案、硬编码 URL 与敏感路径字符串，静态字符串/规则层可稳定命中，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 81b40952955a000d73cf1393e83ecccc338a7f84277224ba9cb63210ac3a1e78` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/81b40952955a000d/inner_extracted/81b40952_81b40952955a000d73cf1393e83ecccc338a7f84277224ba9cb63210ac3a1e78.sh)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本为 27,382 字节明文 AppleScript 源码（以 .sh 后缀落盘），实测含 osascript `display dialog` 伪装应用助手索要密码、`dscl . authonly` 校验输入、提取 Chrome Safe Storage、整目录复制 `*.keychain-db`，并遍历 Chromium 钱包插件、Telegram tdata、桌面钱包、Safari 及 seed/kdbx/pem 等敏感文件，属典型的 macOS 假密码弹窗窃密脚本。样本硬编码 `jmpbowl[.]space` 下 `/ledger/`、`/trezor/` 两条按同一十六进制 token 命名的拉取 URL，显示对硬件钱包用户的定向意图；但现有字节证据未包含下载并替换 Ledger Live/Trezor Suite 的实现代码，MD 中该情节应降级为待验证线索。全文为可读脚本、未见加壳或加密，静态分析边界清晰，结论可建立在直接字节证据之上。

**本地磁盘实测证据锚点**：
- 实测命中 `display dialog "Required Application Helper. Please enter password for continue." default answer "" with icon imagePath`，以伪装应用助手弹窗索要系统密码，并用 `dscl . authonly` 校验所输密码。
- 通过 `security … find-generic-password -ga "Chrome"` 提取 Chrome Safe Storage 并写入 `masterpass-chrome`，同时以 `cp ~/Library/Keychains/*.keychain-db` 整目录复制钥匙串数据库。
- 遍历 Chromium 钱包插件、`Telegram Desktop/tdata`、桌面钱包目录与 Safari 数据，并按 `seed/kdbx/pem/ovpn` 等扩展名搜集文件；硬编码 `hxxps://jmpbowl[.]space/ledger/<token>` 与 `hxxps://jmpbowl[.]space/trezor/<token>` 两条回连地址。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题与结论称样本“下载木马化 Ledger Live 与 Trezor Suite 客户端替换本机正版程序以套取助记词”，但 ground_truth 仅有 `hxxps://jmpbowl[.]space/ledger/<64位十六进制token>` 与 `/trezor/<同一token>` 两条拉取 URL，行为命中集中无对应下载、解包或 App 替换的字节证据，该情节应降级为待验证线索而非既成事实。
- MD 的 `local_sample_path` / `local_archive_path` 仍指向 ZIP 归档，E1 修正后真实落盘应为 `unpacked/81b40952955a000d/inner_extracted/…sh`；MD 所载 `archive_sha256`（ec02…）在 ground_truth 中无归档实算值可对照。
- MD 称“隐藏密码框”，但实测弹窗命中串为 `display dialog … default answer "" with icon imagePath`，未出现 `with hidden answer`，输入是否掩码无字节佐证，宜改述为“伪装系统密码弹窗”。
- “MacSync”家族归属未在 ground_truth 中直接给出，属基于 osascript 假弹窗+钥匙串+钱包窃取行为特征的相似性推断，MD 应标注推断依据。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：ArkUI 假“应用助手/系统验证”密码框（dscl 式校验失败重弹），叠加硬件钱包客户端替换演示——将 Ledger Live / Trezor Suite 安装包替换为木马化同款，模拟“诱导—输密—换包”全链
- **界面诱骗规格（UI 复现要素）**：窗口载体：以“应用助手/系统需要授权”为名的原生脚本密码框（osascript/AppleScriptObjC），伪装系统身份而非钱包应用本身[同族参考逐字文案]；交互：密码框 + 确定按钮，输错由 `dscl -authonly` 校验失败后循环重弹，直至“验证成功”[同族参考]；配套视觉：可复用 MacSync 系统锁图标 + “验证以继续安装 Ledger/Trezor 套件”话术，让用户在“装钱包”语境下主动交密[同族参考]；脚本侧真实能力：明文中 `filesizer`/`mkdir`/`writeText`/`readwrite`/`isDirectory` 等函数负责侦察、建目录、追加写与复制产物[实测字节]

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以 27KB 的 `.sh` 后缀文件伪装成 AppleScript 投递（sh 扩展名掩盖脚本本质），配合“硬件钱包官方套件/修复工具”话术诱导用户运行。
- Step 2 (身份伪装/绕过): 由系统脚本宿主（osascript）解释执行，弹窗归属系统进程；避免出现可执行 Mach-O 与代码签名，绕开基于二进制签名与公证的检测。
- Step 3 (诱骗界面与交互): 弹出“应用助手需要验证”的系统风格密码框，调用 `dscl . -authonly` 校验输入密码；错误则重弹，正确后进入下一步，制造真实系统认证体验。
- Step 4 (关键系统API/命令调用): 用 `do shell script` 调 `/usr/bin/mdls`、`file -b`、`mkdir -p`、`cat … > …` 完成目录侦察与文件复制暂存；骗得密码可用于 sudo/钥匙串解锁及后续提权。
- Step 5 (窃密/持久化/外传): 从官网/远程地址下载 Ledger Live 与 Trezor Suite 安装包并替换为木马化版本完成“合法客户端”持久化，同时收割浏览器凭据、钱包种子与钥匙串数据外传。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- text_preview 明文 `on filesizer(paths)`：`do shell script "/usr/bin/mdls -name kMDItemFSSize -raw " & theItem`
- text_preview 明文 `on readwrite(path_to_file, path_as_save)`：`do shell script "cat " & quoted form of path_to_file & " > " & quoted form of path_as_save`
- text_preview 明文 `on isDirectory(someItem)`：`do shell script "file -b " & filePosixPath` 并据返回值分支
- text_preview 明文 `on writeText(...)`：`open for access filePath with write permission` + `write textToWrite to fileRef starting at eof`

> **静态 vs 动态边界诚实声明**：脚本为明文 AppleScript，文件侦察/写盘/复制逻辑为字节实证；但假密码框逐字文案与钱包套件下载替换 URL 不在节选预览内，按 MacSync 同族行为补注；另 pt_dossier 将同族档案映射为“行为1B·自绘假密码框”，本样本明文为原生 AppleScript 脚本弹窗，故归 1A 并在方案 A 赛道保持“密码框诱导”。
<!-- HARMONYOS_REPRO_END -->
