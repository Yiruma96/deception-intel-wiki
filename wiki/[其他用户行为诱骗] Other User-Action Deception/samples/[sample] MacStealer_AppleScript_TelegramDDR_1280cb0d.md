---
title: "[sample] MacStealer_AppleScript_TelegramDDR_1280cb0d（2026 Chrome/145 3域名轮询+Telegram Bot死信箱无文件AppleScript加载器）"
category: 密码框诱导
platform: macOS
family: MacStealer-DDR
sha256: 1280cb0d807ad5bcfcc45bd65fba3c30eb9cd928adbacbfee99b38908cf2cb7c
archive_sha256: dc71b14454484175dd3cd20cbfc824324338e30b3b1795681fdc70cf77d63a35
first_seen: Historical/LocalPool
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1280cb0d807ad5bc\\inner_extracted\\1280cb0d_1280cb0d807ad5bcfcc45bd65fba3c30eb9cd928adbacbfee99b38908cf2cb7c.applescript"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\1280cb0d807ad5bcfcc45bd65fba3c30eb9cd928adbacbfee99b38908cf2cb7c.zip"
attack_surface: ["macos_applescript_stager", "fileless_osascript_execution"]
coercion_mechanisms: ["applescript_delivery_chain"]
evasion_techniques: ["three_domain_c2_failover", "telegram_bot_dead_drop_resolver", "fileless_curl_to_osascript_pipe"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-DDR]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] MacStealer_AppleScript_TelegramDDR_1280cb0d（2026 Chrome/145 3域名轮询+Telegram Bot死信箱无文件AppleScript加载器）

> **一句话核心结论**：2026 年在野明文 AppleScript 加载器（伪装 `Chrome/145` UA），先轮询 3 个备选 C2 域，全部失效后自动抓取 Telegram 机器人页面 `t[.]me/ax03bot` 的 `<span dir="auto">` 标题动态解析新 C2（死信箱机制），随后按 `txid` 拉取二阶段模块经内存管道直交 `osascript` 弹窗窃密。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `1280cb0d807ad5bcfcc45bd65fba3c30eb9cd928adbacbfee99b38908cf2cb7c` |
| 归档包 SHA-256 / 体积 | `dc71b14454484175dd3cd20cbfc824324338e30b3b1795681fdc70cf77d63a35` / `1,018` 字节（含 `1` 项） |
| 威胁家族 / 平台 / 来源池 | **MacStealer-DDR** / macOS / `MalwareBazaar_LocalMac` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram]] |
| 归档内核心路径 | `1280cb0d807ad5bcfcc45bd65fba3c30eb9cd928adbacbfee99b38908cf2cb7c.applescript` |
| 载荷形态 | `Script/Config` (`1280cb0d807ad5bcfcc45bd65fba3c30eb9cd928adbacbfee99b38908cf2cb7c.applescript`) |
| 静态命中行为特征 | `app_data_harvest, osascript, remote_stage_fetch` |
| 本地实体归档路径（密码 `infected`） | [1280cb0d807ad5bcfcc45bd65fba3c30eb9cd928adbacbfee99b38908cf2cb7c.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1280cb0d807ad5bc/inner_extracted/1280cb0d_1280cb0d807ad5bcfcc45bd65fba3c30eb9cd928adbacbfee99b38908cf2cb7c.applescript) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1280cb0d807ad5bc\inner_extracted\1280cb0d_1280cb0d807ad5bcfcc45bd65fba3c30eb9cd928adbacbfee99b38908cf2cb7c.applescript`) |

## 2. 实测逆向证据与攻击手法剖析

- **三域容灾 + Telegram 死信箱（DDR）抗封禁**：脚本定义 `C2_CANDIDATES`（`9sxgrev[.]pro`、`axj0tw9[.]lol`、`jnoaxfwe[.]info`）逐一发送 `check` 探活期待返回 `success`；当全部 C2 被封禁时自动转入兜底分支，请求 `hxxps://t[.]me/ax03bot` 并用 `sed` 提取页面 `<span dir="auto">` 文本作为最新活动 C2 域名。
- **按受害者追踪码拉取无文件二阶段**：确认活动 C2 后，携带 `txid=762d227e1cebd570408c6fd705b2f771&bmodule` 发起 POST 请求并将响应内容直接经管道送入 `osascript` 在内存解释执行（负责弹出假系统密码框并收割钥匙串与浏览器凭据）。
- **2026 年最新时效实证**：硬编码伪造 `Chrome/145.1.4.11` 的 User-Agent 字符串，证明该 AppleScript 死信箱加载器为 2026 年活跃迭代版本。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 明文 AppleScript 含多域探活 + Telegram 死信箱解析 + 远端回包管道送 `osascript` 特征 | **直接命中** |
| `HSDR` | 监测 `osascript` 子进程 `do shell script` 外联异常域/Telegram 页面并二次派生 `osascript` 密码弹窗 | **直接命中** |
| `3B-Agent` | 阻断运行期弹窗窃取开机密码并联动前置网页来源溯源 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_script_loader`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`clickfix_or_dmg_applescript_delivery`
- **对抗规避手法（`evasion_techniques`）**：`three_domain_c2_failover`, `telegram_bot_dead_drop_resolver`, `fileless_curl_to_osascript_pipe`, `chrome145_ua_spoofing`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该样本为 1,624 字节的明文 AppleScript，可直接提取三枚 C2 候选域、Telegram 死信箱地址、伪装 UA 以及 curl→osascript 管道，因此 SG 静态层完全适用。
- **落盘二进制精确校验**：`SHA-256 = 1280cb0d807ad5bcfcc45bd65fba3c30eb9cd928adbacbfee99b38908cf2cb7c` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1280cb0d807ad5bc/inner_extracted/1280cb0d_1280cb0d807ad5bcfcc45bd65fba3c30eb9cd928adbacbfee99b38908cf2cb7c.applescript)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本是 1,624 字节的完全明文 AppleScript 加载器，硬编码了三枚 C2 候选域以及 Telegram 机器人 `t[.]me/ax03bot` 死信箱解析逻辑，并通过 curl 管道直接交给 osascript 执行远端二阶段。脚本自身不含任何假密码框文案、本地钥匙串读取或窃密代码，“密码框诱导”属性完全取决于远端下发模块，因此静态分析只能确认它是无文件加载与投递链的前端。应将其从密码框诱导主轨改判为静默窃密投递子轨，同时保留三域名轮询、Telegram 死信箱与内存管道执行等已核实证据。

**本地磁盘实测证据锚点**：
- 实测为 1,624 字节的明文 AppleScript，magic 为 `#Mal`，脚本首行含 `#Malware, beware!`，全部逻辑可直接阅读。
- 脚本硬编码了三枚 C2 候选域 `9sxgrev[.]pro`、`axj0tw9[.]lol`、`jnoaxfwe[.]info`，并使用 `Chrome/145[.]1[.]4[.]11` UA 进行存活轮询。
- 脚本通过 `curl -s ... hxxps://t[.]me/ax03bot` 抓取 Telegram 机器人页面标题来解析新 C2，并通过 `| osascript` 管道执行远端二阶段。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题与结论强调“假 System Preferences 密码框窃取钥匙串”，但脚本字节中没有任何密码框文案、钥匙串路径或本地窃密逻辑，因此该行为属于对远端模块的未验证推断。
- MD 记录归档包为 1,018 字节且 archive_sha256 为 `dc71b144...`，但 ground_truth 仅提供解包后的 1,624 字节脚本，因此归档层数据没有本地取证来源。
- MD 的 local_sample_path 指向 zip 归档，而 E1 已将其修正为解包后的内层 .applescript，落盘路径口径尚未同步。
<!-- CLAUDE_AUDIT_END -->
