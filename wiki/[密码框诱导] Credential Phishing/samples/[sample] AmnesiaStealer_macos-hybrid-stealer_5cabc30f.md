---
sha256: 5cabc30fd1bd2f902b0f10810feeb11678392d734cce3ee574e6f1678012de92
family: "AmnesiaStealer"
package: "macos-hybrid-stealer"
app_name: "System Settings (icns spoofed)"
track: 密码框诱导
source: Objective-See / Jamf Threat Labs / MalwareBazaar
first_seen: "2026"
analyzed_at: 2026-12-06
analysis_depth: static_metadata_plus_beh_boundary
ui_self_check: "受害者在 macOS 端经 ClickFix 假 GitHub 下载页粘贴命令执行 AmnesiaStealer 后，Rust 原生 Mach-O 跳过 osascript 直接渲染加载官方 SystemSettings.icns 的原生 NSAlert 假密码框并经 dscl 校验口令，随后利用 sudo 与 APFS 快照（/tmp/.snap_tcc）绕过 TCC 窃取 Safari Cookie 与钥匙串。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\mac\\\\malware\\\\objective_see\\\\AmnesiaStealer.zip"
sample_on_disk: true
platform: macOS
source_pool: local_objective_see
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] AmnesiaStealer经ClickFix投递并弹出非AppleScript原生假系统设置密码框劫持Safari.md"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] AmnesiaStealer经ClickFix投递并弹出非AppleScript原生假系统设置密码框劫持Safari.md"
deception_subtype: ui_fake_password_modal
attack_surface: ["fat Mach-O dual payload", "macOS credential stealer", "ZIP-delivered trojan"]
coercion_mechanisms: ["password prompt social engineering", "credential phishing lure"]
evasion_techniques: ["string obfuscation (no plaintext URLs)", "fat multi-architecture binary", "no code-signing certificates extracted"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI 原生风假系统密码框（Rust/原生 NSAlert 载体，叠加黑5 手法：运行时读取并复用系统设置图标冒充官方身份）；TCC 绕过环节可映射黑2B ACCESS_USER_FULL_DISK 作沙箱边界演示，不实测真实提权"
---
# [深度样本剖析] AmnesiaStealer / `macos-hybrid-stealer`（`5cabc30fd1bd` · Rust 原生 `NSAlert.rs` 假系统设置密码框 × APFS 快照绕过 TCC 实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[AmnesiaStealer.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/AmnesiaStealer.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\AmnesiaStealer.zip`)

> **§4.4 界面诱骗一句话自检**：受害者在伪造 GitHub 的 macOS ClickFix 落地页粘贴命令运行 `AmnesiaStealer` 后，样本内嵌的 Rust 原生模块（`NSAlert.rs`）绕过传统的 `osascript` 命令行监控，直接读取苹果官方 `SystemSettings.icns` 渲染高仿系统密码弹窗并通过 `dscl /Local/Default -authonly` 验证口令真伪，得手后以 `sudo -S` 配合 APFS 快照绕过 TCC 全盘限制窃取 Safari 与钥匙串凭据。

## 一、基础身份与静态指纹（实测 Objective-See 标杆 `M5-03` + MalwareBazaar 2026-10 变体 `5b253125`）

- **标杆归档 SHA-256**：`5cabc30fd1bd2f902b0f10810feeb11678392d734cce3ee574e6f1678012de92`（2026-10 在野关联变体 `agent_389744391.bin`：`5b2531253b7f`）
- **载荷组成（双 ad-hoc 自签名 Rust/Mach-O 架构）**：
  - `AmnesiaStealer/macos-hybrid-stealer`（`5,088,944` B，ad-hoc 自签）
  - `AmnesiaStealer/stream_module`（`5,385,088` B，ad-hoc 自签，支撑交互式会话劫持与 Chrome DevTools 协议窃密）

## 二、实测提取的代码级对抗证据（原生假密码框 + APFS 快照绕过 TCC）

1. **弃用 `osascript`，改用 Rust 绑定原生 AppKit 弹窗并冒用官方系统设置图标**：
   - 二进制内直接检出 Rust 源码路径符号 **`NSAlert.rs`** 与 `NSAlert`，并包含明确跳过脚本分支的调试日志：
     > `"osascript methods skipped. Only direct read (if FDA granted) is attempted."`
   - **直接盗用苹果官方系统图标路径链（跨 macOS Ventura/Sonoma/Sequoia 兼容）**：
     - `/System/Applications/System Settings.app/Contents/Resources/SystemSettings.icns`
     - `/System/Applications/System Preferences.app/Contents/Resources/PrefApp.icns`
     - `/System/Applications/System Preferences.app/Contents/Resources/SystemPreferences.icns`
     - 以及 `ToolbarAdvanced.icns`
2. **本机口令真伪校验与钥匙串解锁链**：
   - `dscl /Local/Default -authonly` → `sudo -S` → `unlock-keychain` → `SecItemCopyMatching` → 读取 `login.keychain-db`、`Chrome Safe Storage`、`Library/Application Support/Google/Chrome`、`Library/Safari`、`Library/Cookies`、`/Desktop/`、`/Documents/`。
3. **APFS 快照绕过 TCC（`kTCCServiceSystemPolicyAllFiles`）实测调试日志**：
   - `"[HYBRID_DEBUG] TCC inject: starting..."`
   - `"/tmp/.snap_tcc"`
   - `"[HYBRID_DEBUG] Safari cookies: trying APFS snapshot bypass..."`
   - 拿到管理员口令后通过 `sudo -S` 挂载 APFS 本地快照绕开 TCC 数据库对 Safari Cookies 与隐私目录的实时拦截。

## 三、端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）落地判据

- **针对“去 `osascript` 化”的新防线**：只监控 `osascript` 进程创建弹窗的旧检测规则对 `AmnesiaStealer`（以及 `PamStealer`、`FlexibleFerret`）完全失效；端侧必须直接在 **窗口服务层（WindowServer / 鸿蒙 ArkUI WindowManager）** 校验：凡 ad-hoc 自签名或三方未知进程调用 `NSAlert` / 原生模态窗加载系统设置图标（`SystemSettings.icns`）且包含隐藏密码框，即刻触发 `UserIAM` 宿主伪造高危阻断。
- **后置提权行为链兜底（HSDR）**：捕获「非系统原生进程关闭含密码框模态窗 → 2 秒内调用 `dscl /Local/Default -authonly` 或 `sudo -S` → 紧跟 `tmutil localsnapshot` / 挂载 `/tmp/.snap_tcc` 访问 `TCC.db` 或 `login.keychain-db`」行为序列，实现双保险阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 解包仅得到两条 cafebabe 魔数的 fat Mach-O，未提取到任何明文行为字符串、URL 或证书（唯一命中的是 Security[.]framework 路径），原 MD 所述 NSAlert.rs、SystemSettings.icns、dscl -authonly、APFS 快照与 ClickFix 投递链均无法在本地字节中复现，故不具备可验证的 SG 静态特征支撑，不保留 SG 层。
- **落盘二进制精确校验**：`SHA-256 = 5cabc30fd1bd2f902b0f10810feeb11678392d734cce3ee574e6f1678012de92` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//mac//malware//objective_see//AmnesiaStealer.zip)

**实证复核摘要**：该样本为 ZIP 信封内封装两条 fat Mach-O 原生载荷的 macOS 窃密木马投递包，成员目录名可佐证 AmnesiaStealer 家族归属；本地字节仅能实证双载荷架构、体积、哈希以及唯一的 Security[.]framework 路径字符串，未见任何明文 URL、证书或可读行为字符串。原报告所述 NSAlert 原生假密码框、dscl 口令校验、APFS 快照绕过 TCC 与 ClickFix 假 GitHub 投递链均无法在 ground_truth 中复现，属于当前静态可解边界之外的行为层推断。因此该样本应保留为密码框诱导子类下的 macOS 恶意载荷，但证据段须按实测字节重写，静态检测层仅可保留 HSDR 与 3B-Agent，SG 层不具备可验证特征支撑。

**本地磁盘实测证据锚点**：
- 样本 AmnesiaStealer.zip 实测 SHA-256 为 5cabc30fd1bd2f902b0f10810feeb11678392d734cce3ee574e6f1678012de92，大小 5,827,962 字节，ZIP 信封魔数 50 4b 03 04 14 00 09 00。
- 解包共 3 个成员，两条主载荷均为 cafebabe 魔数的 fat Mach-O：macos-hybrid-stealer（5,088,944 B，SHA-256 de5748aa…fab55a）与 stream_module（5,385,088 B，SHA-256 e853748c…b67b31a5）。
- 两条 Mach-O 均未提取到明文 URL 与签名证书，唯一行为字符串命中为 /System/Library/Frameworks/Security[.]framework/Versions/A/Security（已 defang）。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称 deep_manual 深度并检出 NSAlert.rs 符号、osascript 跳过日志、SystemSettings.icns/PrefApp.icns 图标链、dscl /Local/Default -authonly 口令校验与 /tmp/.snap_tcc APFS 快照绕过 TCC，但 ground_truth 解包结果中无任何对应字符串、URL 或证书，无法验证，属超出本地字节支撑的行为层叙述。
- 原 MD 未描述 ZIP 内第三个成员 readme.txt，而实测解包 total_members=3、成员名完整列出（AmnesiaStealer/macos-hybrid-stealer、AmnesiaStealer/readme.txt、AmnesiaStealer/stream_module）。
- 自动化初筛标记 E2-UNEXTRACTED-ZIP 与实测已成功解包 3 个成员的事实不符，该标记疑似过时；E8-PLATFORM-NONSTANDARD 也与 macOS Mach-O 的实测平台判定不一致。
- 两条主载荷实测 urls=[]、certs=[]，原 MD 中 ClickFix 假 GitHub 落地页等投递链描述缺乏本地明文网络指示物支撑。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI 原生风假系统密码框（Rust/原生 NSAlert 载体，叠加黑5 手法：运行时读取并复用系统设置图标冒充官方身份）；TCC 绕过环节可映射黑2B ACCESS_USER_FULL_DISK 作沙箱边界演示，不实测真实提权
- **界面诱骗规格（UI 复现要素）**：窗口载体：Rust 原生 Mach-O 直接渲染 NSAlert，跳过 osascript[档案实测·exact_sha256 精确档案 behavior_code=行为5/黑5]；图标伪装：运行时读取 macOS 官方 SystemSettings.icns / SystemPreferences.icns 作为弹窗图标冒充“系统设置”[档案实测·pt_dossier highlight]；标题：拟展示为 System Settings 类系统组件身份[档案参考]；逐字文案与按钮：现有静态字节中无明文（编译期/Rust 运行时拼接），参考家族惯用“系统设置需要您的登录密码，请输入以允许此操作”+输入框+OK/取消，输入错误后循环重弹[同族参考]；还原要求：窗口边框用 macOS 原生 NSAlert 风格、左上角系统设置图标、密码圆点输入框、右下角两个按钮，可加“验证完成后自动关闭”的伪进度态

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 受害者经 ClickFix 假 GitHub 下载页被诱导到终端粘贴命令，下载解包 AmnesiaStealer ZIP（成员：AmnesiaStealer/macos-hybrid-stealer、stream_module、readme.txt），执行 Mach-O 成员 stream_module[MD 行为记录]
- Step 2 (身份伪装/绕过): 5.8MB x86_64/arm64 hybrid 二进制未签名（code_sig.signed=false、entitlements 为空）；应用命名伪装“System Settings”，运行时加载官方 SystemSettings.icns 冒充系统组件身份[档案实测]
- Step 3 (诱骗界面与交互): 跳过 osascript，直接以 Rust 原生 NSAlert 渲染假系统密码框索取 macOS 登录口令，用户输入后经本地 dscl 校验，失败循环重弹[档案/行为记录，逐字文案为同族参考]
- Step 4 (关键系统API/命令调用): _posix_spawnp + _posix_spawn_file_actions_init/adddup2[实测符号] 拉起 sudo/dscl 子进程；配合 sudo 与 APFS 快照（/tmp/.snap_tcc）绕过 TCC 读取受保护数据[MD 行为记录]
- Step 5 (窃密/持久化/外传): 凭 sqlite3 接口读取 Safari Cookie 数据库与钥匙串，打包外传 C2；deep_gt 仅见 hxxp://127[.]0[.]0[.]1: 本地回环，真实 C2 域名为运行时解密[静态边界]

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- _posix_spawnp 及 _posix_spawn_file_actions_init/_adddup2（api_symbols 实测）——支撑通过子进程拉起 sudo/dscl
- _dlopen 与 _sysctlbyname（api_symbols 实测）——动态加载与环境指纹探测
- high_value_strings 含 sqlite3_extension_init 与 “sqlite3_get_table() called with two or more incompatible queries”——浏览器 SQLite Cookire 库读取痕迹
- code_sig.signed=false、entitlements=[]、urls 仅 hxxp://127[.]0[.]0[.]1:[实测]

> **静态 vs 动态边界诚实声明**：未签名状态、POSIX spawn/dlopen 符号与 sqlite3 字符串均由本地字节静态证实；但 NSAlert 逐字文案、sudo 与 APFS 快照具体命令因 Rust 编译期/运行时拼接无法纯静态还原，已依据 exact_sha256 精确档案（Jamf 报告，行为5/黑5）与 AMOS 家族同族动态行为标注 [档案实测]/[同族参考]，未冒充字节直出。
<!-- HARMONYOS_REPRO_END -->
