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
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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
