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
parent_event: "../[APT] RustDoor与GateDoor伪装Visual Studio更新的朝鲜关联macOS后门.md"
attack_surface: macOS_APT_ContextAware_FakePasswordBox
coercion_mechanisms: [context_aware_brand_icon_hijack, single_button_no_cancel, 150s_persistent_modal, developer_compilation_pretext]
evasion_techniques: [rust_native_macho, json_driven_dialog_v2, rc_shell_persistence, hidden_chflags_binary, dscl_authonly_oracle]
solvable_layers: [SG, HSDR, page-tagger, 3B-Agent]
tags: [sample-analysis, APT, DPRK, RustDoor, macOS, 密码框诱导, 动态冒用VisualStudio, 冒用Lark飞书图标, 单按钮150秒假密码框, Safari_Cookies窃取, 私钥PEM_PPK窃密]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\baa676b671e771bf\\baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\baa676b671e771bf04b245e648f49516b338e1f49cbd9b4d237cc36d57ab858d.zip"
sample_on_disk: true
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
