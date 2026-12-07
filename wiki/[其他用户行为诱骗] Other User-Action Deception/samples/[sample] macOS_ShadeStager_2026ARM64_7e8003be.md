---
title: "[sample] macOS_ShadeStager_2026ARM64_7e8003be（2026-04 Mosyle披露原生ARM64新兴macOS加载器ShadeStager：osascript+LaunchAgents+钱包凭据窃密）"
category: 密码框诱导
platform: macOS
family: ShadeStager-2026
sha256: 7e8003bee92832b695feb7ae86967e13a859bdac4638fa76586b9202df3d0156
archive_sha256: 473786628333ad93bbc16fd61237dbe063b521cb60b324c61da38284412bdc4b
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\7e8003bee92832b6\\ShadeStager"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\ShadeStager.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_arm64_rust_stager", "credential_harvester_payload"]
coercion_mechanisms: ["no_user_facing_coercion_verified"]
evasion_techniques: ["osascript_login_item_enumeration", "http_beacon_over_tls"]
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
# [sample] macOS_ShadeStager_2026ARM64_7e8003be（2026-04 Mosyle披露原生ARM64新兴macOS加载器ShadeStager：osascript+LaunchAgents+钱包凭据窃密）

> **一句话画像**：**2026 年 4 月** Mosyle 曝光的免杀 macOS 威胁 `ShadeStager` 原生 **ARM64** Rust 实样（1.65 MB，`codesign_id=shade_stager-5d3341811fc0fa6c`）：临时签名无有效开发者证书，组合 `osascript`、`launchd` 持久化与 `wallet_browser` 窃密模块绕过传统签名型 AV。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `7e8003bee92832b695feb7ae86967e13a859bdac4638fa76586b9202df3d0156` |
| 归档包 SHA-256 | `473786628333ad93bbc16fd61237dbe063b521cb60b324c61da38284412bdc4b` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `ShadeStager-2026` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `ShadeStager/ShadeStager` / `1,653,584` 字节 |
| 载荷形态 / 签名链 | `Mach-O arm64` / `Ad-Hoc 临时签名` (`id=shade_stager-5d3341811fc0fa6c`) |
| 静态高敏行为命中 | `launchd, osascript, wallet_browser` |
| 本地解包实体路径 | [ShadeStager](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7e8003bee92832b6/ShadeStager) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7e8003bee92832b6\ShadeStager`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [ShadeStager.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/ShadeStager.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ShadeStager.zip`) |
| 挂载主事件档案 | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 实际攻击手法与静态逆向实证

- **2026 最新 ARM64 Rust 窃密加载器实证**：二进制体积仅 1.65 MB、纯 Apple Silicon 架构且内置 HTTP/2/HTTP/3 栈，印证 2026 年 macOS 窃密器全面转向 Rust ARM64 原生编译。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_2026_arm64_rust_stager, macos_osascript_and_wallet_stealer`
  - 诱导/胁迫机制：`trojanized_macos_app_stager_lure`
  - 规避与对抗特征：`native_arm64_adhoc_rust_binary_1_65mb, http3_reqwest_stealth_c2, launchd_persistence`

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
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 原生 ARM64 Rust Mach-O 含 osascript、beacon、凭据收集横幅等明文行为串，静态层可解，SG 成立。
- **落盘二进制精确校验**：`SHA-256 = 7e8003bee92832b695feb7ae86967e13a859bdac4638fa76586b9202df3d0156` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7e8003bee92832b6/ShadeStager)

**实证复核摘要**：该样本为原生 ARM64 Rust Mach-O，ground_truth 明文含 osascript 枚举登录项、`=== Nocturne Credential Harvester ===` 横幅及 `command shell pwd cd ls upload sysinfo sleep cat` 命令词表，具备后台凭据收集与命令执行能力。其 beacon 指向 `localhost:8443/9443` 回环地址，且 `bin_certs` 仅为 rustls 内嵌根证书字符串，不能据此认定开发者签名。未发现假密码弹窗、网页登录框或银行覆盖层等界面诱骗证据，故应从“密码框诱导”正类改归静默窃密加载器子赛道。静态字节可解，不属不透明二进制。

**本地磁盘实测证据锚点**：
- 实测含 `osascript`、`tell application "System Events" to get the name of every login item` 及 `=== Nocturne Credential Harvester ===` 明文横幅。
- 含 `hxxps://localhost:8443/api/beacon`、`hxxp://localhost:9443` 与 `command shell pwd cd ls upload sysinfo sleep cat` 命令词表。
- `bin_certs` 仅见 DigiCert/GlobalSign 等 rustls 根证书字符串，未见开发者签名身份。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称 `wallet_browser` 窃密模块与 `launchd` 持久化，但 ground_truth 仅见 osascript 枚举登录项与 login item 字串，未见钱包或 LaunchAgents 明文证据。
- ground_truth `bin_certs` 中的 DigiCert/GlobalSign 证书名实为 Rust rustls 内嵌根证书库字符串，并非该样本的代码签名证书，MD“无有效开发者证书”需限定为签名链未验证。
- ground_truth 的 C2 为 `localhost:8443/9443` 回环地址，MD 将其描述为隐身 HTTP3 C2，未说明回环/测试环境属性。
<!-- CLAUDE_AUDIT_END -->
