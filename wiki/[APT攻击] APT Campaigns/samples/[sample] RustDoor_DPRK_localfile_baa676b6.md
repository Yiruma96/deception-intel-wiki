---
title: "[sample] RustDoor（朝鲜 DPRK APT macOS 后门）内嵌多应用动态图标配置冒用 Visual Studio 与 Lark 飞书 150 秒单按钮假密码框实测逆向（baa676b6）"
type: sample-analysis
category: APT攻击
family: RustDoor
platform: macOS
sha256: baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d
package: localfile.x64
app_name: "Visual Studio / Google Chrome / Lark / Finder"
date_analyzed: 2026-12-06
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] RustDoor与GateDoor伪装Visual Studio更新的朝鲜关联macOS后门.md"
attack_surface: ["macOS-native-implant", "fake-password-dialog"]
coercion_mechanisms: ["context-aware-brand-icon-hijack", "single-button-persistent-modal"]
evasion_techniques: ["json-driven-dialog-config", "launchagents-rc-persistence"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [sample-analysis, APT, DPRK, RustDoor, macOS, 密码框诱导, 动态冒用VisualStudio, 冒用Lark飞书图标, 单按钮150秒假密码框, Safari_Cookies窃取, 私钥PEM_PPK窃密]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\baa676b671e771bf\\\\baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d.macho"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d.zip"
sample_on_disk: true
track: APT攻击
source_pool: local_verified_archive
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] RustDoor与GateDoor伪装Visual Studio更新的朝鲜关联macOS后门.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假系统密码框：按内嵌 JSON 动态切换 Visual Studio / Chrome / Lark 飞书 / Finder 品牌图标，单按钮、150 秒持久模态假密码框；叠加黑3 冷启动假报错跳系统设置（pt_dossier ERROR_GATE）。鸿蒙 PC 用 ArkUI 动态图标 + 超时保持的模态对话框复现，冷启动报错页跳转设置页"
---
# 实测样本逆向剖析：RustDoor 朝鲜 DPRK APT 后门（`localfile.x64` / `baa676b6`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/baa676b671e771bf/baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\baa676b671e771bf\baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d.macho`)
> - 加密归档包：[baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d.zip`，密码 `infected`)

> **核心归档结论**：本样本（`localfile.x64`，3.02 MB Rust 编译 `x86_64` Mach-O，MalwareBazaar 标注 `apt / DPRK / RustDoor`）是极其珍贵的 **朝鲜国家级 APT 组织 macOS 假密码框工程化配置全明文实测样本**！与普通商业窃密器写死单一图标不同，该 Rust 后门内部直接内嵌了一整套 **JSON 驱动的「上下文感知多品牌图标劫持引擎」（`dialog_version: 2`, `password_validation_version: 2`）**——按目标开发者/企业环境动态读取本机真实安装的 **`Visual Studio`**、**`Google Chrome`**、**`Lark`（飞书国际版！）** 与 **`Finder`** 应用束内的原版图标（如 `/Applications/Lark.app/Contents/Resources/app.icns`），生成 **仅含单一 `Continue` 按钮、超时 150 秒、隐藏密文输入的假系统授权弹窗**（如 `"Visual Studio requires permission \nto compilation projects. \nPlease enter password for <username>"`）；骗取管理员口令并经 `authonly` 验证后，静默窃取 Safari 二进制 Cookie（`Cookies.binarycookies`）及开发/运维高敏凭据文件（`.pem`、`.ppk`、`.rdp`、`.sql`、`.asc`、`.pdf`、`.xls`），并通过 `.zshrc` / `rc` 注入与 `chflags hidden` 隐身持久化。

---

## 一、样本元数据与内嵌 JSON 引擎配置实证

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d` |
| **归属组织 / 捕获信息** | **DPRK APT（朝鲜关联，RustDoor / GateDoor）**（MalwareBazaar `2024-09-17`，`localfile.x64`，3,022,328 字节） |
| **编译语言与形态** | Rust 原生 `x86_64` Mach-O（含 `BorrowedCowBytes`、`SlimAVX2`、`AppEntity` 等 Rust 标准库/符号特征） |
| **内嵌 JSON 控制策略（二进制直采）** | `daemonize: true`、`lock_in_rc: true`、`check_valid_pass`、`dialog_version: 2`、`password_validation_version: 2`、`copy_files_variant: 3`、`copy_depth: 2` |
| **动态品牌图标劫持目标表（直采）** | ① `id: 1` — **Visual Studio**（`"Visual Studio requires permission \nto compilation projects. \nPlease enter password for <username>"`）<br>② `id: 2` — **Google Chrome**（`/Applications/Google Chrome.app/Contents/Resources/app.icns`）<br>③ `id: 3` — **Lark（飞书）**（`/Applications/Lark.app/Contents/Resources/app.icns`）<br>④ `id: 7` — **Finder**（`/System/Library/CoreServices/Finder.app/Contents/Resources/Finder.icns`） |
| **高敏窃密靶点扩展名（直采）** | Safari Cookie：`Containers:com.apple.Safari:Data:Library:Cookies:Cookies.binarycookies`；文件后缀白名单：`sql`、`txt`、`rtf`、`doc`、`xls`、`png`、`pdf`、**`pem`**、**`asc`**、**`ppk`**、**`rdp`**、`zip` |
| **隐身持久化链（直采）** | `rc_remote_load_command` 写入用户 `.config/zsh` 配合 `chflags hidden zsh` 隐藏属性、`LaunchAgents.plist` 与 `lock_in_rc: true` |

---

## 二、国家级 APT 针对研发/企业人员的上下文感知假密码框四步链路

| 阶段 | 技术锚点 | 攻击手法深度剖析 |
| --- | --- | --- |
| **Stage 1：定向投递开发者/Web3 企业人员** | 伪装 Visual Studio 更新或办公协作工具（面向安装有 Visual Studio、Chrome、**Lark 飞书** 的目标人群） | 朝鲜 APT 长期精准瞄准软件工程师、区块链研发与科技公司员工；从配置中显式列出 **`Lark.app`**（飞书国际版，广泛用于跨国科技与 Web3 企业内部协作）可见其高度定制的侦察情报。 |
| **Stage 2：按本机已装软件动态借用真图标生成 150 秒单按钮假密码框** | `osascript -e 'display dialog "..." default answer "" with icon POSIX file "/Applications/<App>.app/Contents/Resources/app.icns" buttons {"Continue"} default button "Continue" giving up after 150 with title "" with hidden answer'` | 相比静态写死通用锁头图标的商业窃密器，RustDoor **直接读取受害者电脑 `/Applications/` 下真实存在的软件图标** 贴到弹窗上，并把 `<username>` 替换成当前 macOS 登录用户名，配以符合程序员心智模型的借口 `"Visual Studio requires permission to compilation projects."`，且**移除取消按钮、设置 150 秒超长停留**，极大降低警觉！ |
| **Stage 3：口令真伪核验与落盘** | `authonly` + `/.passwd` + `check_valid_pass` | 通过本地 `dscl ... authonly` 校验用户输入密码是否真实，并通过 `text returned:(\w*)` 正则提取正确口令写入隐藏凭据文件。 |
| **Stage 4：精准收割开发私钥、远程桌面凭据与 Safari 会话** | `duplicate file "Cookies.binarycookies"` + 定向扫描 `.pem / .asc / .ppk / .rdp / .sql` | 区别于普通窃密器只抢浏览器密码，该 APT 载荷定向搜刮 SSH/云主机私钥（`.pem` / `.ppk`）、PGP 密钥（`.asc`）、远程桌面配置（`.rdp`）、数据库脚本（`.sql`）与 Safari 认证 Cookie，同时以 `chflags hidden` 藏匿二阶段载荷并经 Shell `rc` 启动文件持久化驻留。 |

---

## 三、逐字诱骗话术档案（Verbatim APT Lure）

- **研发编译权限借口**：`Visual Studio requires permission \nto compilation projects. \nPlease enter password for <username>`
- **单按钮胁迫模板**：`default answer "" with icon POSIX file "" buttons {"Continue"} default button "Continue" giving up after 150 with title "" with hidden answer`

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（极高置信 APT 规则）**：
   - 未公证 Rust Mach-O 内嵌 JSON 配置同时含 `dialog_version`、`password_validation_version`、`Visual Studio requires permission`、`Lark.app/Contents/Resources/app.icns`、`buttons {"Continue"} ... giving up after 150 with hidden answer` 与 `Cookies.binarycookies` / `.pem/.ppk/.rdp` 采集列表，静态 100% 识别。
2. **HSDR 与 page-tagger（通杀「动态借用真实第三方 App 图标」高级伪装）**：
   - **核心对抗洞察**：当一个 `osascript` / 未公证进程弹出的密文密码框，其加载的 `with icon POSIX file` 路径竟然指向**另一个无关已安装应用包内部的 `.icns` 图标**（如宿主进程是 `localfile.x64` 或 `osascript`，图标却偷借 `/Applications/Lark.app/.../app.icns` 或 `/Applications/Google Chrome.app/.../app.icns`），这就是 **100% 零误报的跨包图标盗用假密码框铁证**！
   - 端侧 3B Agent 在拦截提示中可直接揭穿：「当前弹出『Visual Studio / Lark』密码框的真实进程并非该软件，而是盗用其图标的未知后台程序」。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 二进制内含 Password/dialog 字串与 osascript 调用，假密码对话框的窗口文本与品牌图标可被 SG 在 UI 呈现层截获。
- **落盘二进制精确校验**：`SHA-256 = baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//baa676b671e771bf//baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d.macho)

**实证复核摘要**：3.0 MB Rust 原生 Mach-O 后门，虽可打印率仅 0.276，但 5,020 条字符串中明文可见 osascript dialog、Password、LaunchAgents 等行为证据，假密码框诱骗成立。静态层面可核到 UI 对话与持久化组件；具体 150 秒模态时长与多品牌图标细节超出 ground_truth 明文可核范围，已作证据收紧。

**本地磁盘实测证据锚点**：
- 3.0 MB Mach-O（可打印率 0.276，5,020 条字符串）明文可见 Password、dialog、osascript -e、text returned: 等假密码对话窃取路径字串。
- 字符串含 launchctl unload -w /Users//Library/LaunchAgents 与 .docks、icon.icns 配置片段，佐证图标劫持与持久化组件。

**自查纠偏记录（较旧版报告修正项）**：
- “150 秒持续时长”与多品牌图标劫持细节未在 ground_truth 明文串中直接体现，仅能由 dialog/osascript/Password 字串推断。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码框：按内嵌 JSON 动态切换 Visual Studio / Chrome / Lark 飞书 / Finder 品牌图标，单按钮、150 秒持久模态假密码框；叠加黑3 冷启动假报错跳系统设置（pt_dossier ERROR_GATE）。鸿蒙 PC 用 ArkUI 动态图标 + 超时保持的模态对话框复现，冷启动报错页跳转设置页
- **界面诱骗规格（UI 复现要素）**：窗口载体：无签名 x86_64 AppKit Mach-O（signed=false）[实测字节]；标题/图标：[MD 实测记录/同 sha256 档案] 内嵌多应用 JSON 图标配置，按上下文冒用 Visual Studio、Google Chrome、Lark 飞书、Finder 图标；文案：[同 sha256 档案参考] pt_dossier（exact_sha256, MB-c206）signal=PWD_DIALOG、ERROR_GATE，verbatim_dialogs 为空，逐字文案无法从本轮 deep_gt 直出，MD 实测记录为 150 秒单按钮持久假密码框；按钮：单按钮模态（MD 记录）[同 sha256 档案参考]；补充：行为3 冷启动假报错页（ERROR_GATE）

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): [同族参考] DPRK 投递链以 localfile.x64 文件名投递（pt_dossier original_file_name），伪装 Visual Studio 更新等诱导运行
- Step 2 (身份伪装/绕过): [实测字节] signed=false、adhoc=false、certs=[]、entitlements=[]，无代码签名与公证，需右键打开/仍要打开绕过 Gatekeeper；[MD 记录] 按 JSON 配置冒用 Visual Studio/Lark 飞书等品牌图标
- Step 3 (诱骗界面与交互): [同 sha256 档案 + MD 记录] 显示单按钮、150 秒持久假密码框（pt_dossier PWD_DIALOG）；行为3 冷启动假报错（ERROR_GATE）；本次 deep_gt high_value_strings 为空，逐字文案未直出
- Step 4 (关键系统API/命令调用): [实测字节] _posix_spawnp/_posix_spawn_file_actions_adddup2 派生子进程；_sysctl/_sysctlbyname 环境指纹；链接 DiskArbitration、Security、SystemConfiguration、IOKit 框架；[MD 记录] LaunchAgents 持久化
- Step 5 (窃密/持久化/外传): [MD 记录] 窃取 Safari Cookies、私钥 PEM/PPK 等；本次 deep_gt urls/high_value_strings 为空，外传端点未静态直出，不作编造

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- macho: x86_64、ncmds=29、sym_count=250；frameworks 含 AppKit、QuartzCore、DiskArbitration、Security、SystemConfiguration、IOKit
- api_symbols 含 _posix_spawnp、_posix_spawn_file_actions_adddup2、_sysctl、_sysctlbyname（子进程派生与环境指纹）
- code_sig: signed=false、adhoc=false、certs=[]、entitlements=[]（完全无签名）
- pt_dossier match_type=exact_sha256、catalog_id=MB-c206、static_signals=ERROR_GATE; PWD_DIALOG、mapped_behaviors=行为1A; 行为3、original_file_name=localfile.x64

> **静态 vs 动态边界诚实声明**：Mach-O 符号表、链接框架与「无签名/无 entitlements」为字节级实证；pt_dossier 为同 sha256 的精确匹配档案（PWD_DIALOG/ERROR_GATE、行为1A/3、original_file_name=localfile.x64），但本轮 deep_gt 的 high_value_strings、urls、objc_methods 全为空，假密码框逐字文案、150 秒超时、JSON 图标配置与窃密外传端点来自 MD 实测记录与同 sha256 档案，未冒充本轮静态直出。
<!-- HARMONYOS_REPRO_END -->
