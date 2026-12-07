---
title: "[sample] APT_DPRK_BotKingRustSupplyChain_74d3447e（朝鲜Rust crates.io arrayref供应链投毒ARM64原生后门t_rust_arm64）"
category: APT攻击
platform: macOS
family: BotKing
sha256: 74d3447e7cf99c99ea01a16332ec27432dfb0f491e10e67cd118065a60483306
archive_sha256: 4abd1fc21cdc6b162b4f4c8476201c4cfad22c11e3c29dad354703a64f710471
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\74d3447e7cf99c99\\inner_extracted\\74d3447e_t_rust_arm64"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\BotKing.zip"
attack_surface: ["macos_rust_supply_chain", "arm64_native_implant"]
coercion_mechanisms: ["build_time_crate_dependency_execution"]
evasion_techniques: ["compiled_rust_native_binary", "no_plaintext_ioc_strings", "developer_build_context_blending"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, BotKing]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "对应鸿蒙 PC 模拟目标：构建期供应链注入——仿 ohpm/npm 依赖包在构建脚本中拉起原生 arm64 植入体（无 UI、零交互），以 posix_spawn 派生受控子进程；演示 ohos.permission.ACCESS_USER_FULL_DISK 过度授权与开发者构建上下文混入。"
---
# [sample] APT_DPRK_BotKingRustSupplyChain_74d3447e（朝鲜Rust crates.io arrayref供应链投毒ARM64原生后门t_rust_arm64）

> **一句话核心结论**：真实 Objective-See `BotKing.zip` 实测 ARM64 Rust 原生后门 `t_rust_arm64`（`74d3447e7cf9`，1.7 MB），与 Wiz 披露的朝鲜 `arrayref` Rust 生态供应链投毒高度重合，专攻使用 Apple Silicon Mac 的 Web3/区块链开发者终端。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `74d3447e7cf99c99ea01a16332ec27432dfb0f491e10e67cd118065a60483306` |
| 归档包 SHA-256 / 体积 | `4abd1fc21cdc6b162b4f4c8476201c4cfad22c11e3c29dad354703a64f710471` / `1,709,037` 字节（含 `2` 项） |
| 威胁家族 / 平台 / 来源池 | **BotKing** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）]] |
| 归档内核心路径 | `BotKing/t_rust_arm64` |
| Mach-O 架构 / 签名链 | `arm64` / `Ad-Hoc 临时签名` (`id=t_rust_arm64`) |
| 静态命中行为特征 | `browser_or_wallet_theft, launchd_persist` |
| 本地实体归档路径（密码 `infect3d`） | [BotKing.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/74d3447e7cf99c99/inner_extracted/74d3447e_t_rust_arm64) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\74d3447e7cf99c99\inner_extracted\74d3447e_t_rust_arm64`) |

## 2. 实测逆向证据与攻击手法剖析

- **开源包供应链无界面落地边界**：Ad-Hoc ARM64 Rust 载荷在开发者 `cargo build` 阶段静默落地，命中 `browser_or_wallet_theft` 与 `launchd_persist`，此类供应链场景无前端诱骗弹窗，必须依赖 `SG + HSDR`（构建子进程落地未签名二进制并读取钱包/写入持久化）兜底。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_developer_supply_chain`, `macos_apt_implant`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`malicious_rust_crate_dependency_build`
- **对抗规避手法（`evasion_techniques`）**：`rust_arm64_native_implant`, `adhoc_t_rust_arm64_id`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为未加壳、未加密的 ARM64 Mach-O 原生二进制，具备可检索的明文 Rust/HTTP/TLS 通用串与已知家族哈希，可支撑文件级哈希与字符串静态匹配；但实测无钱包、launchd 或 C2 明文，原报告宣称的签名链核验与行为串命中不成立，SG 仅能以哈希与通用库串为依据。
- **落盘二进制精确校验**：`SHA-256 = 74d3447e7cf99c99ea01a16332ec27432dfb0f491e10e67cd118065a60483306` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/74d3447e7cf99c99/inner_extracted/74d3447e_t_rust_arm64)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：实测对象为 3,072,096 字节的 ARM64 Mach-O 原生二进制（SHA-256 74d3447e…），解包自 BotKing 归档，伴生一份仅含公开报道链接的 172 字节 readme.txt。二进制明文仅呈现 Rust 网络/加密生态通用串，urls、签名与行为命中均为空，无法在字节层验证钱包窃取、launchd 持久化或具体 C2，原报告的相关强断言属推断。样本虽非加壳或全加密二进制，可做哈希与字符串静态匹配，但恶意语义高度依赖策展 readme 的家族归属，静态深度应如实限定在元数据与通用串层面。

**本地磁盘实测证据锚点**：
- 本地实测文件 SHA-256 为 74d3447e7cf99c99…，大小 3,072,096 字节，魔数 cffaedfe 证实为 ARM64 Mach-O；解包内容仅 BotKing/readme.txt 与 BotKing/t_rust_arm64 两项。
- 该 Mach-O 的 urls、certs、beh_hits 均为空，明文中仅见 Rust 生态通用串（如 getrandom 的 Node.js ES module 提示、hxxp://invalid uri…、HTTP/2.0/HTTP/3.0 与 TLS 握手枚举），未见钱包路径、launchd 标签或 C2 地址。
- readme.txt 为 172 字节、魔数 424f544b（BOTK），仅含策展说明与两条防点报道链接 hxxps://www[.]wiz[.]io/blog/rust-supply-chain-attack-on-arrayref-significant-overlap-with-dprk-campaigns 与 hxxps://x[.]com/L0Psec/status/2090495990809682205。

**自查纠偏记录（较旧版报告修正项）**：
- 报告称核心载荷约 1.7 MB，实测文件为 3,072,096 字节（约 2.9 MB），体积口径不符。
- 报告标注静态命中 browser_or_wallet_theft、launchd_persist，但 ground_truth 中 beh_hits 为空，无任何行为串证据支撑。
- 报告称存在 Ad-Hoc 签名 id=t_rust_arm64 并以苹果开发者签名链支撑 SG；实测 bin_certs 仅为 DigiCert/GlobalSign/SSL.com 等 TLS 根证书名称串，未验证代码签名。
- 报告的归档 SHA-256 4abd1fc… 与 1,709,037 字节在本地取证 JSON 中无对应项，E1 已改为指向解包内层 74d3447e…，归档哈希与体积未复核。
- 报告所述 launchd 持久化与钱包窃取无明文证据，实测仅见通用 plist DTD 与 HTTP/TLS 库串；readme.txt 中的 hxxps 链接属策展引用，不应计为样本 IOC。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`rat_loader_dropper`）
- **对应鸿蒙 PC 模拟目标**：对应鸿蒙 PC 模拟目标：构建期供应链注入——仿 ohpm/npm 依赖包在构建脚本中拉起原生 arm64 植入体（无 UI、零交互），以 posix_spawn 派生受控子进程；演示 ohos.permission.ACCESS_USER_FULL_DISK 过度授权与开发者构建上下文混入。
- **界面诱骗规格（UI 复现要素）**：无 UI：[实测字节] deep_gt 中 high_value_strings 与 urls 均为空，二进制无窗口/文案/按钮字符串；植入体在开发者 cargo build 构建上下文中静默执行，等效『零交互』投递，无需任何用户点击或权限弹窗。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 通过被投毒的 Rust crates.io 依赖（仿冒/受控 arrayref 类 crate）在受害者 cargo build 时由构建脚本拉起 ARM64 植入体 t_rust_arm64（[MD/同族参考：供应链投毒]）；二进制本身为独立原生可执行体。
- Step 2 (身份伪装/绕过): 使用 ad-hoc 签名 signing_id='t_rust_arm64'（无证书、无 Entitlements），以合法构建产物形态混入开发目录；ARM64 原生 Rust 二进制无解释器/脚本特征，规避静态规则。
- Step 3 (诱骗界面与交互): 无任何 UI 交互——不弹窗、不索权、无文案（deep_gt 无明文字符串可直接证实）。
- Step 4 (关键系统API/命令): 导入 posix_spawnp、posix_spawn_file_actions_init/adddup2/destroy、posix_spawnattr_init/setflags/setpgroup/setsigdefault/destroy，以受控文件描述符、进程组与信号派生外部子进程；sysctlbyname 用于采集主机信息。
- Step 5 (窃密/持久化/外传): 回连域名、窃密目标与持久化路径在静态明文中均未出现（urls=[]、high_value_strings=[]），需动态或后续载荷分析补充，标注静态边界。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O arm64，ncmds=18、sym_count=193，api_symbols 实测含 _posix_spawnp、_posix_spawn_file_actions_adddup2、_posix_spawnattr_setpgroup、_sysctlbyname
- code_sig：signed=true 但 adhoc=true，signing_id='t_rust_arm64'，entitlements=[]、certs=[]
- high_value_strings=[]、urls=[]（无任何明文 IOC，支持『开发者构建上下文混入』判断）
- size=3072096 字节，runtimes=[]、frameworks=[]（纯原生静态链接形态）

> **静态 vs 动态边界诚实声明**：进程派生 API 与 ad-hoc 签名由符号表/CodeDirectory 直接证实；但 C2、窃密目标与持久化路径无任何明文字符串，无法纯静态还原，按供应链植入体同族行为补充并标注参考。
<!-- HARMONYOS_REPRO_END -->
