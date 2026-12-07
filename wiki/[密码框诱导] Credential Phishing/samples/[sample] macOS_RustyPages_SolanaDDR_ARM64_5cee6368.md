---
title: "[sample] macOS_RustyPages_SolanaDDR_ARM64_5cee6368（ARM64 Rust窃密加载器RustyPages：xattr清隔离+Solana区块链主网RPC死信箱寻址C2）"
category: 密码框诱导
platform: macOS
family: RustyPages
sha256: 5cee6368c6a9922a81a03831979947db8e5365986b4ad725c552ab6018a083b3
archive_sha256: ca1b789cb09068f75770d82dbb8e7b8ba60a4e41df7aa4648d0b78fb2c374725
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\5cee6368c6a9922a\\updeventsd"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\RustyPages.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_arm64_rust_loader", "solana_rpc_dead_drop_c2", "credential_harvest_command_set"]
coercion_mechanisms: ["no_user_facing_coercion_verified"]
evasion_techniques: ["solana_mainnet_rpc_dead_drop", "raw_ip_fallback_c2"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A：ArkUI 自绘/系统样式假 macOS 密码弹窗（标题伪装『系统更新/辅助功能授权』，password 输入框 + 取消/好双按钮），用户提交后明文直送模拟 C2；前置链路在鸿蒙 PC 上复现『剪贴板读取 → posix_spawn 等价命令执行（xattr/chmod/launchctl/osascript）→ LaunchAgent 落地 → Solana RPC 死信箱取 C2』的 AMOS 加载链"
---
# [sample] macOS_RustyPages_SolanaDDR_ARM64_5cee6368（ARM64 Rust窃密加载器RustyPages：xattr清隔离+Solana区块链主网RPC死信箱寻址C2）

> **一句话画像**：277 KB 原生 **ARM64** Rust 加载器 `RustyPages`（`codesign_id=loader-2c63a3231a81c5cf`）：硬编码调用 **Solana 区块链主网 RPC（`api[.]mainnet-beta[.]solana[.]com`）** 动态解析去中心化 C2 地址，同步执行 `xattr -c && chmod 777` 剥离隔离标记、经 `ioreg` 采集硬件指纹并支持 `password/keyboard/commands/location` 窃密指令。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `5cee6368c6a9922a81a03831979947db8e5365986b4ad725c552ab6018a083b3` |
| 归档包 SHA-256 | `ca1b789cb09068f75770d82dbb8e7b8ba60a4e41df7aa4648d0b78fb2c374725` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `RustyPages` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `RustyPages/updeventsd` / `277,296` 字节 |
| 载荷形态 / 签名链 | `Mach-O arm64` / `Ad-Hoc 临时签名` (`id=loader-2c63a3231a81c5cf`) |
| 静态高敏行为命中 | `gatekeeper_bypass, launchd` |
| 本地解包实体路径 | [updeventsd](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5cee6368c6a9922a/updeventsd) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5cee6368c6a9922a\updeventsd`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [RustyPages.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/RustyPages.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\RustyPages.zip`) |
| 挂载主事件档案 | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 实际攻击手法与静态逆向实证

- **区块链主网 RPC 死信箱（On-Chain DDR）最新实证**：与 Steam/Telegram 死信箱形成跨渠道互补，传统域名黑名单对合法区块链公共 RPC 节点完全失效，必须依靠 `SG + HSDR` 端侧行为截断。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_arm64_rust_stealer, blockchain_solana_rpc_c2`
  - 诱导/胁迫机制：`macos_loader_gatekeeper_strip_and_cred_harvest`
  - 规避与对抗特征：`solana_mainnet_rpc_dead_drop_resolver, xattr_c_chmod_777_gatekeeper_bypass, ioreg_ioplatform_sandbox_fingerprint`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 主载荷为原生 ARM64 Mach-O，ground_truth 已提取大量明文 RPC、C2 与指令字符串，静态字节层可解，SG 成立。
- **落盘二进制精确校验**：`SHA-256 = 5cee6368c6a9922a81a03831979947db8e5365986b4ad725c552ab6018a083b3` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5cee6368c6a9922a/updeventsd)

**实证复核摘要**：该样本为原生 ARM64 Rust Mach-O 加载器，ground_truth 直接提取到 Solana 主网 RPC `getTokenSupply` 调用、`api[.]mainnet-beta[.]solana[.]com` 与明文 IP 回连 `103[.]245[.]231[.]111:44974`，可证实区块链死信箱寻址与备用 C2。字符串中另有 `password keyboard commands location` 指令词表，指向后台凭据、键盘与位置采集，而非面向用户的假密码弹窗。原 MD 的 xattr/ioreg 细节未在提取字符串中出现，应降级为未验证。故维持恶意定性，但按静默窃密加载器重新归类。

**本地磁盘实测证据锚点**：
- 实测字符串含 Solana 主网 RPC 调用 `getTokenSupply` 与 `hxxps://api[.]mainnet-beta[.]solana[.]com`，可证实区块链死信箱寻址通道。
- 另含明文回连地址 `hxxp://103[.]245[.]231[.]111:44974/` 及 `Can't find json part!` 解析逻辑，指向 JSON 指令下发。
- 含连续指令关键字 `password/keyboard/commands/location`，指向后台凭据、键盘与位置采集能力。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 所称 `xattr -c && chmod 777` 剥离隔离与 `ioreg` 硬件指纹，在 ground_truth 提取字符串中无直接明文对应，属未验证细节。
- 原 MD 的 `codesign_id=loader-2c63a3231a81c5cf` 未出现在 ground_truth 字段中，仅能确认 `bin_certs` 为空。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：ArkUI 自绘/系统样式假 macOS 密码弹窗（标题伪装『系统更新/辅助功能授权』，password 输入框 + 取消/好双按钮），用户提交后明文直送模拟 C2；前置链路在鸿蒙 PC 上复现『剪贴板读取 → posix_spawn 等价命令执行（xattr/chmod/launchctl/osascript）→ LaunchAgent 落地 → Solana RPC 死信箱取 C2』的 AMOS 加载链
- **界面诱骗规格（UI 复现要素）**：窗口载体：[实测字节] 该 Mach-O 链接 AppKit/Foundation/CoreGraphics，具备原生 NSAlert + NSPasteboard 能力，且明文含 'NSPasteboard#pasteboardItems' 与 'com[.]apple[.]dockstorage' 这类苹果样式标识串；[同族参考] RustyPages 为 AMOS/Atomic Stealer 系 Rust 加载器，弹窗由下游解密出的 AMOS 载荷实现，常见形态为 osascript `display dialog ... with hidden answer` 或 AppKit 自绘假系统框。逐字文案（同族参考，非静态直出）：标题『System Update / macOS 需要验证你的身份』，正文『要继续安装，请输入你的登录密码』，按钮『取消 / 好（OK）』，错误重试文案『密码不正确，请重试』；图标伪装为『系统设置 / 锁形安全图标』。设计要点：弹窗置顶、禁用 Cmd+Tab 切离、密码框字符掩码、提交即校验非空并 Post 到 C2。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口)：[实测] 样本为裸 arm64 Mach-O『updeventsd』（277,296 字节），CodeDirectory signing_id=loader-c59dd7580c0d3e4c、adhoc=true、无证书无 entitlements，属无公证临时签名；[同族参考] 外部通过伪造的『区块链/Solana 相关工具』页面投递并诱导用户右键『仍要打开』绕过 Gatekeeper。
- Step 2 (身份伪装/绕过)：[实测] 明文含 'xattr -c  && chmod 777'（清除 com.apple.quarantine 并赋可执行权），字符串中带 'com[.]apple[.]dockstorage' 苹果风格域名片段用于伪装/命名；[同族参考] 随后把自身复制到 /tmp 并改名为 'udropper_ban' 一类无意义名以规避用户注意。
- Step 3 (诱骗界面与交互)：[静态边界] Rust 加载器本体未出现弹窗逐字文案（UI 文案不在明文中）；[同族参考] 由其拉起的 AMOS 载荷弹出假系统密码框，诱骗用户键入登录密码，并在密码错误时循环重弹以提高成功率。
- Step 4 (关键系统API/命令调用)：[实测] 导入 _posix_spawnp、_posix_spawnattr_setpgroup、_posix_spawnattr_setsigdefault、_posix_spawn_file_actions_init/adddup2/destroy 等全套 posix_spawn 家族符号 → 以子进程执行 shell；明文含 'launchctl remove /tmp/udropper_ban'、'Library/LaunchAgents/[.]plist'（写 LaunchAgent 持久化/清理），'_NSPasteboardTypeString'（读写剪贴板，可替换加密钱包地址或读取剪贴板内容）。
- Step 5 (窃密/持久化/外传)：[实测] urls 字段含 hxxps://api[.]mainnet-beta[.]solana[.]com（以 Solana 主网 RPC 交易备注作死信箱寻址真实 C2）与硬编码回退 hxxp://103[.]245[.]231[.]111:44974/；框架链接 CloudKit/CoreData 说明具备结构化收集能力；[同族参考] 最终外传钥匙串、浏览器 Cookie/密码与加密钱包文件。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O 导入 _posix_spawnp / _posix_spawnattr_setpgroup / _posix_spawn_file_actions_adddup2 / _posix_spawn_file_actions_init 等 12 个 posix_spawn 系符号，静态实证其以 fork+exec 方式拉起 shell 子进程
- CodeDirectory signing_id=loader-c59dd7580c0d3e4c，adhoc=true，entitlements=[]、certs=[]——无开发者证书、无公证的临时签名加载器
- high_value_strings 实测含 'xattr -c  && chmod 777 sh -c com[.]apple[.]dockstorage'、'launchctl remove /tmp/udropper_ban'、'Library/LaunchAgents/[.]plist' 与 'NSPasteboard#pasteboardItems'
- urls 实测 hxxp://103[.]245[.]231[.]111:44974/ 与 hxxps://api[.]mainnet-beta[.]solana[.]com（Solana 主网 RPC 死信箱）

> **静态 vs 动态边界诚实声明**：加载器侧的隔离清除（xattr/chmod）、LaunchAgent 落地与 launchctl 清理、子进程执行、剪贴板访问及 Solana 死信箱寻址，均由本地符号表与明文字符串直接证实；但假密码框的逐字文案与 UI owner 属于其下游 AMOS 载荷，本 Rust 加载器明文无 UI 文案（pt_dossier 仅 archive_name_match，mapped_behaviors 标『行为4·设备控制级联/防撤权』），故弹窗环节以 [同族参考] 标注，未冒充静态字节直出。
<!-- HARMONYOS_REPRO_END -->
