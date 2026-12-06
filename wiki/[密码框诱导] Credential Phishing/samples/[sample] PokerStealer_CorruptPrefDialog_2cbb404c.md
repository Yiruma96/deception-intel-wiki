---
title: "[sample] PokerStealer_CorruptPrefDialog_2cbb404c（3.3KB Bash脚本谎称偏好设置文件损坏弹osascript假密码框+sudo提权外传）"
category: 密码框诱导
platform: macOS
family: PokerStealer
sha256: 2cbb404c723382af5075054756456ec1a6792f2c2da425781920b21e8d2afddf
archive_sha256: 6947750b3c84a933d88d9ef794494b47a6fd3dfe2c8c9cc0c5e27d10a2d6e400
first_seen: ObjectiveSee_Archive
parent_event: "[[[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\PokerStealer (CorPref).zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\PokerStealer (CorPref).zip"
attack_surface: ["macos_fake_password_dialog", "macos_sudo_privesc"]
coercion_mechanisms: ["corrupt_preference_file_scare_lure", "username_personalized_osascript_pwd_dialog"]
evasion_techniques: ["plain_bash_3kb_script", "sudo_stdin_privesc", "php_mailer_exfil"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, PokerStealer]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] PokerStealer_CorruptPrefDialog_2cbb404c（3.3KB Bash脚本谎称偏好设置文件损坏弹osascript假密码框+sudo提权外传）

> **一句话核心结论**：真实 Objective-See `PokerStealer (CorPref).zip` 实测 `Pokerstealer.sh`（`2cbb404c7233`），函数 `request_password()` 以 `A corrupt preference file has...` 系统报错恐吓弹出带当前用户名的 `osascript` 隐藏口令框，随即借 `sudo -S` 提权并将口令与公网 IP 回传 `psidude[.]com/mailer/mail.php`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `2cbb404c723382af5075054756456ec1a6792f2c2da425781920b21e8d2afddf` |
| 归档包 SHA-256 / 体积 | `6947750b3c84a933d88d9ef794494b47a6fd3dfe2c8c9cc0c5e27d10a2d6e400` / `3,317` 字节（含 `2` 项） |
| 威胁家族 / 平台 / 来源池 | **PokerStealer** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串]] |
| 归档内核心路径 | `PokerStealer (CorPref)/Pokerstealer.sh` |
| 载荷形态 | `Script/Text` (`PokerStealer (CorPref)/Pokerstealer.sh`) |
| 静态命中行为特征 | `launchd_persist, osascript, osascript_hidden_pwd_dialog, remote_stage_fetch, sudo_stdin_privesc` |
| 本地实体归档路径（密码 `infect3d`） | [PokerStealer (CorPref).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/PokerStealer (CorPref).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\PokerStealer (CorPref).zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **个性化用户名报错弹窗模板**：脚本动态插入 `${the_username}` 构造 `"password for the user account ${the_username} to continue:"` 提升可信度，堪称后来 AMOS/Poseidon/MacSync 假密码弹窗脚本的早期经典原型。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_fake_password_dialog`, `macos_sudo_privesc`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`corrupt_preference_file_scare_lure`, `username_personalized_osascript_pwd_dialog`
- **对抗规避手法（`evasion_techniques`）**：`plain_bash_3kb_script`, `sudo_stdin_privesc`, `php_mailer_exfil`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
