---
sha256: f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276
family: "FlexibleFerret / BeaverTail (DPRK Contagious Interview)"
package: "Chrome.MediaPatcher / versus.pkg / windows.body"
app_name: "MediaPatcher.app / InstallerAlert.app (spoofed)"
track: APT攻击
source: Objective-See / SentinelOne / MalwareBazaar
first_seen: "2025-01 / 2026-07"
analyzed_at: 2026-12-06
analysis_depth: deep_byte_verified
ui_self_check: "求职开发者在朝鲜 Contagious Interview 虚假视频面试网页遭遇「摄像头/会议组件故障」报错提示，被诱导下载运行伪装补丁（macOS MediaPatcher.app / versus.pkg 或 Windows windows.body），其中 macOS 端直接弹出原生 Swift 假系统密码框循环窃取开机口令并弹假 Gatekeeper 损坏弹窗掩护后台后门持久化。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\f101fda6093f1275\\\\f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276.js"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276.zip"
sample_on_disk: true
platform: Windows
source_pool: local_verified_archive
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md"
deception_subtype: silent_infostealer_dropper
attack_surface: ["remote payload staging (Vercel)", "portable Node.js runtime abuse", "loader.js execution chain"]
coercion_mechanisms: ["developer tooling disguise", "silent unattended execution"]
evasion_techniques: ["hidden PowerShell window relaunch", "self-restart guard (_restarted)", "trusted-domain payload hosting"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [深度样本剖析] FlexibleFerret & BeaverTail（朝鲜 Contagious Interview · `MediaPatcher.app` 原生 Swift 假密码框 × `versus.pkg` 假损坏弹窗 × `windows.body` 双端实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f101fda6093f1275/f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276.js) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f101fda6093f1275\f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276.js`)
> - 加密归档包：[f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：朝鲜国家级团伙 Lazarus / Famous Chollima 在 `Contagious Interview` 行动中，通过假视频面试网页刻意制造“摄像头或会议插件故障”报错，诱导目标开发者下载运行 `MediaPatcher.app`（`bundle_id: Chrome.MediaPatcher`）或 `versus.pkg`；程序跳过 `osascript`，直接用原生 Swift `NSAlert + NSSecureTextField` 弹出循环校验假系统密码框（逐字原话 `"Enter your password to allow this."` / `"Incorrect password. Please re-enter your password."`），并辅以伪造 Gatekeeper 提示 `"This file is damaged and cannot be opened"` 掩护后台植入持久化后门与窃取钱包助记词。

## 一、双端实测样本证据清单（macOS 标杆 `M1A-05` + SentinelOne `versus.pkg` + MalwareBazaar 2026-07 `BeaverTail`）

| 平台 / 阶段 | 实测载体与标识 | 签名 / 伪装特征 | 核心恶意行为与持久化 |
| :--- | :--- | :--- | :--- |
| **macOS 假密码框实测（Objective-See `M1A-05`）** | `FlexibleFerret/CDrivers.zip`（**`83,187,816` B** 重型膨胀包，内嵌完整 Go 1.x 编译工具链 `bin/go` + **`MediaPatcher.app`**） | `bundle_id: Chrome.MediaPatcher`；核心 UI 二进制 `MediaPatcher`（`268,928` B）为 **ad-hoc 自签名 Swift 原生 GUI** | 原生 `NSAlert + NSSecureTextField` 假密码框 + 搜寻 `Mnemonic`（助记词）+ 持久化 **`LaunchAgents/com.driver9990as7tpatch.plist`** |
| **macOS 合法签名伪装包（SentinelOne 实证）** | `versus.pkg`（SHA-1 `388ac48764927fa353328104d5a32ad825af51ce`），含 `InstallerAlert.app`、`versus.app`、`zoom`（`ee7a5573...`）与 `postinstall.sh` | 盗用有效 Apple 开发者签名（Team ID **`58CD8AD5Z4`** / Dev ID **`VFYPGAKSLY`**，后被苹果吊销），Bundle ID `Mac-Installer.InstallerAlert` | `postinstall.sh` 静默运行 `/var/tmp/zoom` 连向 `zoom.callservice[.]us` 并落盘 `LaunchAgents/com.zoom.plist` 指向 `/private/var/tmp/logd` |
| **Windows 2026-07 实测加载器（MalwareBazaar）** | `windows.body`（SHA-256 **`f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276`**，`2026-07-10` 捕获，标签 `BeaverTail, ContagiousInterview, FamousChollima`） | 隐藏窗口重启批处理（`powershell -WindowStyle Hidden`），绕过本地无 Node.js 环境限制 | 自动下载官方 `nodejs.org` MSI 并用 `msiexec /a ... /qn` 解压便携版 `node.exe` → 创建 `%APPDATA%\VSCODE\` → 从 `http://cleverstack-ext30341.vercel[.]app/api/package` 与 `/api/g?st=...` 拉取运行 `loader.js` |

## 二、实测逐字诱骗话术原话（提取自 `MediaPatcher` 二进制与 `versus.app`）

1. **原生 Swift 假系统密码框逐字原话（提取自 `MediaPatcher.app` Mach-O 字符串段）**：
   - 首次弹窗引导语：**`"Enter your password to allow this."`**
   - 输错口令重弹恐吓语：**`"Incorrect password. Please re-enter your password."`**
   - 留空/拒输阻断语：**`"Please enter your password. The password field cannot be empty."`**
   - 底层 UI 控件类符号实证：`@_OBJC_CLASS_$_NSAlert` + **`@_OBJC_CLASS_$_NSSecureTextField`**（完全不依赖 `osascript`！）。
2. **伪造 macOS Gatekeeper 损坏报错掩护原话（提取自 `versus.app` / SentinelOne 拆解）**：
   - **`"This file is damaged and cannot be opened"`**
   - **心理麻痹意图**：当 `postinstall.sh` 已在后台成功启动 `/var/tmp/zoom` 并写完 `LaunchAgents/com.zoom.plist` 后，刻意前台弹出仿冒 Gatekeeper 的“文件已损坏无法打开”报错窗，让受害者误以为“安装包损坏没跑起来”，从而彻底放弃排查并继续配合假面试官。

## 三、端侧四阶段交互行为链还原

1. **LinkedIn 假猎头 / GitHub Issue 精准设局**：朝鲜操作员冒充 Web3/科技企业招聘官邀约线上视频面试（或向 GitHub 仓库发假 Issue 推荐 `ffmpeg.sh` 修复脚本）。
2. **面试网页故意报错诱装补丁**：受害者点击面试会议链接后，网页刻意报错“摄像头驱动/视频编解码异常”，提示必须立即下载并安装 `VCam` / `CameraAccess` / `MediaPatcher` / `versus.pkg` 修复组件。
3. **双层界面欺骗（假系统密码框 + 假 Gatekeeper 损坏提示）**：
   - 若为 `MediaPatcher.app` 变体：冷启动立即拉起原生 `NSAlert + NSSecureTextField` 假密码框，无视空输入与错误输入死循环校验，直至窃取开机密码并解锁钱包助记词；
   - 若为 `versus.pkg` 变体：借助 PKG 安装向导合法索取管理员密码触发 `postinstall.sh` 静默植入持久化后门，同时弹出 `"This file is damaged and cannot be opened"` 假报错掩盖入侵；
   - 若为 Windows 变体（`windows.body`）：点击或粘贴运行后隐藏窗口自拉便携版 Node.js 落地 `%APPDATA%\VSCODE\loader.js` 执行 `BeaverTail` 凭据与浏览器扩展钱包窃取。

## 四、面向端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）的落地判据

- **“在线视频面试网页报错 → 诱导下载外部驱动/视频补丁”跨进程强链（3B Agent 零误报红线）**：浏览器处于招聘/视频会议上下文时，页面抛出摄像头/麦克风错误并诱导下载非官网的 `.pkg`/`.dmg`/`.zip`（含 `MediaPatcher`、`VCam`、`CameraAccess`、`CDrivers`）或粘贴运行脚本，属于国家级 APT `Contagious Interview` 高危强特征。
- **反原生 Swift 假密码框 & 假 Gatekeeper 报错双重盲区**：
  1. 窗口宿主校验：非系统认证宿主（`bundle_id = Chrome.MediaPatcher`，ad-hoc 自签）弹出含 `NSSecureTextField` 且文案为 `"Enter your password to allow this."` 的认证窗，一档直接拦截；
  2. 假损坏弹窗异常识别：任何三方未公证或新落地 `/var/tmp/` 的进程，一边弹窗宣称 `"This file is damaged and cannot be opened"`、一边却在后台向 `~/Library/LaunchAgents/` 写入持久化 `.plist`（如 `com.zoom.plist` / `com.driver9990as7tpatch.plist`），属于极高置信 APT 掩护行为。
- **Windows 便携 Node.js 落地监控**：HSDR 拦截“隐藏 PowerShell 批处理调用 `msiexec /a node-*.msi /qn` 解压便携 Node 并从 `*.vercel.app` 拉取脚本写入 `%APPDATA%\VSCODE\` 执行”的典型 `BeaverTail` 行为链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为 4037 字节全明文批处理脚本，含可直接提取的 hxxp URL、node[.]exe 解压路径与 loader[.]js 执行链，SG 静态字符串/行为规则可完全命中，故保留 SG 层。
- **落盘二进制精确校验**：`SHA-256 = f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//f101fda6093f1275//f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276.js)

**实证复核摘要**：该样本实为一份 4037 字节的 Windows 批处理投递脚本：以隐藏 PowerShell 窗口自重入启动，动态拉取 nodejs[.]org 最新 Node.js MSI 解压为便携运行时，随后加载同目录 `VSCODE\loader[.]js`，并从 hxxp://cleverstack-ext30341[.]vercel[.]app 的 `/api/g` 与 `/api/package` 端点取回远程载荷，属典型的「借开发者工具链静默投递」模式，无任何面向用户的交互提示。ground_truth 中 `has_pwd_input: false`，且不含 macOS、Swift、osascript 或 pkg 相关字节，故原 MD 所述 MediaPatcher.app 原生假密码框、versus.pkg 与假 Gatekeeper 弹窗均无法在本地样本中验证，应视为叙述与实体错配。静态分析边界在于：本脚本仅为一级投递器，其最终载荷（loader[.]js 及 Vercel 下发内容）未包含在 ground_truth 中，因此「窃密木马」定位系基于投递链形态的合理推断，下游具体家族与持久化行为尚不可字节级确认。

**本地磁盘实测证据锚点**：
- 本地实测为 4037 字节批处理脚本（magic `0a 40 65 63 68 6f 20 6f` → `@echo off`），首行以 `powershell -WindowStyle Hidden` 隐藏窗口重启自身，并带 `%~1 neq "_restarted"` 自重入守卫。
- 脚本经 PowerShell 读取 hxxps://nodejs[.]org/dist/index[.]json 获取最新版本，下载 `node-v*-x64[.]msi` 解压为便携运行时，最终执行 `%~dp0VSCODE\loader[.]js`，失败则静默 `timeout 1` 退出。
- 内置远程载荷端点 hxxp://cleverstack-ext30341[.]vercel[.]app/api/g?st=WmFYWE5aNFBFbUNoaHFldkE5OXFzdz09... 与 hxxp://cleverstack-ext30341[.]vercel[.]app/api/package（已 defang），符合借助合法云托管做载荷分发的手法。

**自查纠偏记录（较旧版报告修正项）**：
- MD 通篇宣称 macOS 原生 Swift NSAlert+NSSecureTextField 假密码框循环、MediaPatcher.app、versus.pkg 与假 Gatekeeper 弹窗，但 ground_truth 中样本实为 4KB Windows 批处理脚本（magic `0a 40 65 63 68 6f 20 6f` 即 `@echo off`，调用 cmd[.]exe/PowerShell），不含任何 macOS/Swift/osascript 字节。
- ground_truth 明确 `has_pwd_input: false`，MD 引用的「Enter your password to allow this.」等逐字原话在样本中无法验证，属原报告脑补或张冠李戴。
- 文件名后缀为 `.js`，但实际字节为批处理脚本；MD 的 `analysis_depth: deep_manual` 与本地仅脚本层可核的实况不符。
- MD 声称的后门持久化、双端 windows.body 落地等行为在 ground_truth 中无对应字节或解包事实支撑。
<!-- CLAUDE_AUDIT_END -->
