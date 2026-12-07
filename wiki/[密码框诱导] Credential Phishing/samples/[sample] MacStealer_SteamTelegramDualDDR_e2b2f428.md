---
title: "[sample] MacStealer_SteamTelegramDualDDR_e2b2f428（101KB Universal Fat窃密器集成Steam主页+Telegram双死信箱解析C2）"
category: 密码框诱导
platform: macOS
family: MacStealer-DualDDR
sha256: e2b2f42878dbbb41e09cd46f2495d8e645abe352e69f48c122e046d0c5d3b82a
archive_sha256: ad2518573824ca0755bb014df73b68cc4ddfc87c984415741cfa2d02e82e89d1
first_seen: 2025-2026
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Vidar Stealer 330MB膨胀ISO、TikTok盗版视频与Telegram死信箱C2.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\e2b2f42878dbbb41\\inner_extracted\\e2b2f428_e2b2f42878dbbb41e09cd46f2495d8e645abe352e69f48c122e046d0c5d3b82a.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\e2b2f42878dbbb41e09cd46f2495d8e645abe352e69f48c122e046d0c5d3b82a.zip"
attack_surface: ["macos_stealer_loader", "dual_dead_drop_c2_resolution"]
coercion_mechanisms: ["remote_applescript_execution_chain"]
evasion_techniques: ["steam_profile_dead_drop", "telegram_bot_dead_drop", "launchd_persistence"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-DualDDR]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Vidar Stealer 330MB膨胀ISO、TikTok盗版视频与Telegram死信箱C2.md"
deception_subtype: ui_fake_password_modal
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] MacStealer_SteamTelegramDualDDR_e2b2f428（101KB Universal Fat窃密器集成Steam主页+Telegram双死信箱解析C2）

> **一句话核心结论**：101 KB Universal Fat macOS 窃密加载器（Ad-Hoc 标识 `3becfb33...UBF-5555...`），罕见同时集成 **Steam 社区个人主页**（`steamcommunity[.]com/id/phefuckxia`）与 **Telegram 机器人**（`t[.]me/phefuckxiabot`）双死信箱（DDR）动态解析活动 C2，随后拉起 `osascript` 假密码框并写入持久化。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `e2b2f42878dbbb41e09cd46f2495d8e645abe352e69f48c122e046d0c5d3b82a` |
| 威胁家族 / 平台 | **MacStealer-DualDDR** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Vidar Stealer 330MB膨胀ISO、TikTok盗版视频与Telegram死信箱C2]] |
| 归档内文件名 / 体积 | `e2b2f42878dbbb41e09cd46f2495d8e645abe352e69f48c122e046d0c5d3b82a.macho` / `101,536` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Ad-Hoc 临时签名` (`id=3becfb33490122224b7328caaad4b324UBF-5555494403fb7250d3a63a2ba2e004bb98ebff1d`) |
| 静态行为特征命中 | `launchd_persist, osascript, remote_stage_fetch` |
| 本地样本实体路径 | [e2b2f42878dbbb41e09cd46f2495d8e645abe352e69f48c122e046d0c5d3b82a.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e2b2f42878dbbb41/inner_extracted/e2b2f428_e2b2f42878dbbb41e09cd46f2495d8e645abe352e69f48c122e046d0c5d3b82a.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e2b2f42878dbbb41\inner_extracted\e2b2f428_e2b2f42878dbbb41e09cd46f2495d8e645abe352e69f48c122e046d0c5d3b82a.macho`) |

## 2. 实测逆向证据与攻击手法剖析

- **跨平台双死信箱抗查封架构**：静态提取出两条高信誉合法社交平台解析地址 `hxxps://steamcommunity[.]com/id/phefuckxia` 与 `hxxps://t[.]me/phefuckxiabot`，任何一方被封仍可经另一渠道恢复 C2 寻址。
- **双架构轻量外联**：链接 `libcurl.4.dylib`，静态命中 `osascript`、`launchd_persist` 与 `remote_stage_fetch`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | Ad-Hoc Universal Fat 二进制同时内置 `steamcommunity.com/id/*` + `t.me/*` + `osascript` + `LaunchAgents` | **直接命中** |
| `HSDR` | 监测非游戏/聊天进程请求 Steam/Telegram 页面解析文本后立即派生 `osascript` 密码框 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`clickfix_or_pirated_game_delivery`
- **对抗规避手法（`evasion_techniques`）**：`steam_profile_dead_drop_resolver`, `telegram_bot_dead_drop_resolver`, `universal_fat_adhoc_ubf`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 明文 AppleScript 死信箱解析、LaunchAgents 写入与 osascript 执行链都在字节中直接可读，SG 静态层能产出有效的行为特征。
- **落盘二进制精确校验**：`SHA-256 = e2b2f42878dbbb41e09cd46f2495d8e645abe352e69f48c122e046d0c5d3b82a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e2b2f42878dbbb41/inner_extracted/e2b2f428_e2b2f42878dbbb41e09cd46f2495d8e645abe352e69f48c122e046d0c5d3b82a.macho)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本是 101,536 字节的 Universal Fat Mach-O。明文字符串显示，它通过 AppleScript 把 Steam 个人页昵称与 Telegram 机器人消息解析为当前活动域名，再以 `curl ... | osascript` 拉取并执行远程脚本，同时写入 `~/Library/LaunchAgents` 并经 `launchctl load` 持久化。双死信箱解析机制在字节层已得到确证。『假密码框』只能推断到 osascript 远程脚本执行这一层，ground_truth 没有直接的对话框文本；MD 中的 Ad-Hoc 签名标识同样没有字节佐证。

**本地磁盘实测证据锚点**：
- Universal Fat Mach-O，101,536 字节，magic `cafebabe00000002`，无签名证书（certs 为空）。
- AppleScript 从 `hxxps://steamcommunity[.]com/id/phefuckxia` 与 `hxxps://t[.]me/phefuckxiabot` 提取域名，拼接出 `hxxp://<domain>/api[.]php?check=1` 及 `get[.]php?oid=` 的取址链。
- 写入 `~/Library/LaunchAgents` 的 plist 以 `/usr/bin/osascript` 为执行体，并经 `launchctl load com[.]<random>[.]plist` 持久化；远程脚本以 `curl -s ... | osascript` 拉起。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称的 Ad-Hoc 签名标识 `3becfb33...UBF-5555...` 在 ground_truth 中找不到对应字节（certs 为空，也没有该标识串），属于不可验证内容。
- parent_event 挂接到 Windows 家族 Vidar Stealer 事件，与这一 macOS 载荷之间没有字节层关联，属于误挂。
- MD 的『假密码框』在 ground_truth 中只能支持到 `/usr/bin/osascript` 与 `curl ... | osascript` 远程执行链，没有直接包含 hidden answer 对话框提示文本。
<!-- CLAUDE_AUDIT_END -->
