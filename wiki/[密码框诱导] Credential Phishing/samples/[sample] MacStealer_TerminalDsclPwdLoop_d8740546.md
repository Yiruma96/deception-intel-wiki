---
title: "[sample] MacStealer_TerminalDsclPwdLoop_d8740546（445字节终端死循环System Password假提示+dscl实时验密+sudo静默提权）"
category: 密码框诱导
platform: macOS
family: MacStealer-TerminalPwdPhish
sha256: d874054687ce5bf99ac4c83791e6f60c7b00db67091de6fe08985d7d56f7a8d2
archive_sha256: 901f07507b31405ca725fa8e015002a046cc0c80dc7178b349e3f3d10fe4955d
first_seen: 2025-2026
parent_event: "[[[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d874054687ce5bf99ac4c83791e6f60c7b00db67091de6fe08985d7d56f7a8d2.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d874054687ce5bf99ac4c83791e6f60c7b00db67091de6fe08985d7d56f7a8d2.zip"
attack_surface: ["macos_terminal_fake_password_prompt", "macos_sudo_privesc"]
coercion_mechanisms: ["infinite_terminal_system_password_loop", "live_dscl_password_verification"]
evasion_techniques: ["cli_prompt_evading_gui_dialog_monitors", "plaintext_tmp_pass_cache", "quarantine_bypass", "sudo_stdin_privesc"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-TerminalPwdPhish]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] MacStealer_TerminalDsclPwdLoop_d8740546（445字节终端死循环System Password假提示+dscl实时验密+sudo静默提权）

> **一句话核心结论**：仅 445 字节的极简高危 Bash 脚本：完全放弃 GUI `osascript` 弹窗，改在终端内用 `while true` 死循环打印仿 `sudo` 提示 `System Password: `，实时调用 `dscl . -authonly` 校验用户输入直到正确，将明文密码写入 `/tmp/.pass` 后用 `sudo -S` 静默运行远端载荷 `putuartana[.]com/ftwo/update`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `d874054687ce5bf99ac4c83791e6f60c7b00db67091de6fe08985d7d56f7a8d2` |
| 威胁家族 / 平台 | **MacStealer-TerminalPwdPhish** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密]] |
| 归档内文件名 / 体积 | `d874054687ce5bf99ac4c83791e6f60c7b00db67091de6fe08985d7d56f7a8d2.sh` / `445` 字节 |
| 载荷形态 / 签名链 | `Script/Text` / `无签名/脚本` (`id=N/A`) |
| 静态行为特征命中 | `dscl_pwd_verify, quarantine_bypass, remote_stage_fetch, sudo_stdin_privesc` |
| 本地样本实体路径 | [d874054687ce5bf99ac4c83791e6f60c7b00db67091de6fe08985d7d56f7a8d2.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/d874054687ce5bf99ac4c83791e6f60c7b00db67091de6fe08985d7d56f7a8d2.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d874054687ce5bf99ac4c83791e6f60c7b00db67091de6fe08985d7d56f7a8d2.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **绕过 GUI 弹窗监控的 CLI 密码框诱骗**：传统仅监控 `osascript`/`AppKit` 弹窗的检测器对此脚本完全盲视——它在受害者已打开的 Terminal 中伪装系统口令提示，以 `dscl . -authonly "$username" "$password"` 确保密码 100% 真实后才跳出循环。
- **明文缓存与无缝 root 提权**：验密成功后将口令落盘 `/tmp/.pass`，随即下载 `hxxps://putuartana[.]com/ftwo/update`、清除隔离属性并以 `sudo -S` 无弹窗提权执行。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 445 字节脚本直接包含 `while true` + `dscl . -authonly` + `/tmp/.pass` + `sudo -S` 四件套 | **直接命中** |
| `HSDR` | 监测交互式 Shell 调用 `dscl . -authonly` 校验口令、写入 `/tmp/.pass` 及管道 `sudo -S` | **直接命中** |
| `3B-Agent` | 在上游网页诱导打开终端粘贴命令阶段即前置截断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_terminal_fake_password_prompt`, `macos_sudo_privesc`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`infinite_terminal_system_password_loop`, `live_dscl_password_verification`
- **对抗规避手法（`evasion_techniques`）**：`cli_prompt_evading_gui_dialog_monitors`, `plaintext_tmp_pass_cache`, `quarantine_bypass`, `sudo_stdin_privesc`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
