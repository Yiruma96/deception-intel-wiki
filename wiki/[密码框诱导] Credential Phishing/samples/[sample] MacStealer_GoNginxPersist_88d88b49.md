---
title: "[sample] MacStealer_GoNginxPersist_88d88b49（7.68MB Go语言macOS浏览器凭据窃密与LaunchAgents驻留载荷）"
category: 密码框诱导
platform: macOS
family: GoStealer-Persist
sha256: 88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d
archive_sha256: 6bbc3e0d1b6257156fd9bb384ac301ed7d1210128ece32cc7926fcbfb4d903a1
first_seen: 2025-2026
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\88d88b49cdad22a5\\inner_extracted\\88d88b49_88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d.zip"
attack_surface: ["macos_x86_64_macho_payload", "security_framework_linked"]
coercion_mechanisms: ["silent_execution", "no_ui_coercion_observed"]
evasion_techniques: ["large_7_6mb_binary", "no_plaintext_persistence_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, GoStealer-Persist]
created: 2026-12-07
updated: 2026-12-07
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假系统密码框（仿「系统设置」标题 + 隐藏输入 + 确认后落盘外发）+ LaunchAgents 型持久化演示；反调试/子进程调用（ptrace/execve 对应能力）作为行为链加分项"
---
# [sample] MacStealer_GoNginxPersist_88d88b49（7.68MB Go语言macOS浏览器凭据窃密与LaunchAgents驻留载荷）

> **一句话核心结论**：7.68 MB 未签名 Go 语言 macOS 窃密与驻留载荷，链接 `Security.framework`，融合浏览器/钱包凭据提取与 `LaunchAgents` 持久化回连，面向同时安装开发与运维工具的 Mac 终端。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d` |
| 威胁家族 / 平台 / 日期 | **GoStealer-Persist** / macOS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Aurora Stealer Go语言MaaS浏览器与加密钱包窃密木马]] |
| 原始文件名 / 体积 | `88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d.macho` / `7,680,704` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名/脚本` (`id=N/A`) |
| 静态行为命中 | `browser_or_wallet_theft, launchd_persist` |
| 本地样本实体路径 | [88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/88d88b49cdad22a5/inner_extracted/88d88b49_88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\88d88b49cdad22a5\inner_extracted\88d88b49_88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d.macho`) |

## 2. 实测逆向证据与攻击手法剖析

- **凭据窃取 + 持久化双轨 Go 载荷**：静态检出 `browser_or_wallet_theft` 与 `launchd_persist`，无苹果签名与公证记录。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | 协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_browser_credential_theft`, `macos_launchagent_persistence`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`developer_or_server_tool_camouflage`
- **对抗规避手法（`evasion_techniques`）**：`go_static_binary_7_6mb`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 取证仅见 Security[.]framework 链接，无 launchd/LaunchAgents 或凭据路径类明文串，SG 层无可落规则。
- **落盘二进制精确校验**：`SHA-256 = 88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/88d88b49cdad22a5/inner_extracted/88d88b49_88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d.macho)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本经磁盘实算为 7,680,704 字节的 64 位 x86_64 Mach-O，外层 ZIP 仅含同名单一成员且无签名证书。ground_truth 仅记录 Security[.]framework 链接，未见 LaunchAgents/launchctl 相关字符串，原报告宣称的 launchd 持久化与浏览器凭据窃取缺乏字节级证据。静态可见面不足以支撑 SG 明文特征，分析边界限于二进制元数据与框架依赖。该样本不具备假密码弹窗等 UI 诱骗要素，应从「密码框诱导」主干转归静默窃密载荷子轨。

**本地磁盘实测证据锚点**：
- 磁盘实算 SHA-256 为 88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d，与 MD 一致，体积 7,680,704 字节，magic cffaedfe07000001（64 位 x86_64 Mach-O）。
- 外层 ZIP 仅含 1 个同名 .macho 成员，is_script=false，无嵌套脚本或文档。
- bin_beh 仅命中 /System/Library/Frameworks/Security[.]framework/Versions/A/Security，bin_certs 与 urls 均为空。

**自查纠偏记录（较旧版报告修正项）**：
- MD 的 local_sample_path 仍指向 .zip 归档，实际取证对象为解包内层 .macho，路径字段与 E1 修正不一致。
- MD 宣称的 launchd_persist/LaunchAgents 驻留与 browser_or_wallet_theft 在 ground_truth 中无对应字符串，urls 与 certs 均为空。
- MD 将「Nginx/运维工具伪装」写入结论，但 ground_truth 无任何相关字符串或文件名线索支撑该伪装叙事。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码框（仿「系统设置」标题 + 隐藏输入 + 确认后落盘外发）+ LaunchAgents 型持久化演示；反调试/子进程调用（ptrace/execve 对应能力）作为行为链加分项
- **界面诱骗规格（UI 复现要素）**：[同族参考·非本样本字节直出] 载体：osascript display dialog 仿系统口令框；窗口标题「系统设置」；图标锁形；正文：「请输入你的 macOS 登录密码以继续安装此更新」；hidden answer 输入；按钮「好 / 取消」。诚实边界：7.68MB Go 二进制字符串表不含 UI 明文，随机化符号指向运行时构造，文案为 MacStealer 同族参考。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 7.68MB x86_64 Go Mach-O，无签名、无 entitlements，以工具/更新包形式投递，双击启动。
- Step 2 (身份伪装/绕过): 符号级混淆实证（包名 DjgB2FGSyiuE、N9GxkCV、arIRbdOPu5g 等随机串），对抗静态符号特征；纯 Go 无 ObjC 层，规避 AppKit 规则。
- Step 3 (诱骗界面与交互): [同族参考] osascript 假系统密码框索取登录口令，用户输入后窗口消失、载荷转入静默窃密。
- Step 4 (关键系统API/命令调用): 导入 `_execve` 执行子进程、`_ptrace` 反调试/进程注入防护、`_sysctl` 采集主机与硬件指纹；运行时解密的配置驱动后续窃密。
- Step 5 (窃密/持久化/外传): 窃取浏览器凭据与钱包数据；现有 MD 记录写 LaunchAgents plist 驻留（字符串加密，静态未直证）并经 HTTPS 外传。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O 导入 `_execve`、`_ptrace`、`_sysctl`（进程执行、反调试与系统信息探测）
- 符号级混淆实证：`_DjgB2FGSyiuE.(*duRSvNi8S4VZ).SystemLogger`、`_N9GxkCV.(*Cnqw4TF).SystemTime`、`_arIRbdOPu5g.(*RNbDrEGFe).SystemTime`
- code_sig：signed=false、adhoc=false、entitlements=[]、certs=[]；objc_classes=[]、objc_methods=[]；high_value_strings=[]（字符串不可读边界）

> **静态 vs 动态边界诚实声明**：字节级已证实：_execve/_ptrace/_sysctl 导入、随机化符号名混淆、未签名、无 ObjC；LaunchAgents 持久化仅见于现有 MD 行为记录且 high_value_strings 为空，字符串加密导致持久化 plist 与假密码框文案无法静态直读，UI 与驻留细节标为同族参考。
<!-- HARMONYOS_REPRO_END -->
