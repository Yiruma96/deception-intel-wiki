---
title: "[sample] OSX_Calisto_TCCSQLInjection_81c127c3（铁证直出TCC.db SQL注入自授kTCCServiceAccessibility辅助功能权限+sudo提权）"
category: 高危权限诱导
platform: macOS
family: OSX.Calisto
sha256: 81c127c3cceaf44df10bb3ceb20ce1774f6a9ead0db4bd991abf39db828661cc
archive_sha256: aadb39de7d9b88f457fd1ad2f0f3a260e20a0066bc8ed6e9c836372d48d62d45
first_seen: ObjectiveSee_Archive
parent_event: "[[[事件] OSX Calisto伪装知名杀毒软件安装向导骗取管理员密码开启远程登录案]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Calisto.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Calisto.zip"
attack_surface: ["macos_tcc_database_tampering", "macos_fake_av_installer", "macos_keychain_theft", "macos_sudo_privesc"]
coercion_mechanisms: ["fake_intego_antivirus_installer_admin_pwd_lure"]
evasion_techniques: ["direct_sqlite_tcc_db_accessibility_insert", "sudo_stdin_privesc", "launchd_persistence"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 高危权限诱导, OSX.Calisto]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] OSX_Calisto_TCCSQLInjection_81c127c3（铁证直出TCC.db SQL注入自授kTCCServiceAccessibility辅助功能权限+sudo提权）

> **一句话核心结论**：真实 Objective-See `Calisto.zip` 实测核心二进制（`81c127c3ccea`，5.19 MB），静态直接提取出篡改系统隐私数据库的铁证 SQL：`TCC.db "INSERT or REPLACE INTO access VALUES('kTCCServiceAccessibility','com.intego.M..."`，实证攻击者借假杀毒安装器骗取管理员口令后直接改写 `TCC.db` 自授辅助功能权限并外传钥匙串至 `40[.]87[.]56[.]192`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `81c127c3cceaf44df10bb3ceb20ce1774f6a9ead0db4bd991abf39db828661cc` |
| 归档包 SHA-256 / 体积 | `aadb39de7d9b88f457fd1ad2f0f3a260e20a0066bc8ed6e9c836372d48d62d45` / `5,191,240` 字节（含 `3` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.Calisto** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] OSX Calisto伪装知名杀毒软件安装向导骗取管理员密码开启远程登录案]] |
| 归档内核心路径 | `Calisto/Calisto` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `browser_or_wallet_theft, launchd_persist, sudo_stdin_privesc, tcc_db_access` |
| 本地实体归档路径（密码 `infect3d`） | [Calisto.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Calisto.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Calisto.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **TCC 隐私数据库直接 SQL 篡改铁证**：无签名 x86_64 Mach-O 明文包含针对 `TCC.db` 的 `INSERT or REPLACE INTO access VALUES('kTCCServiceAccessibility', 'com.intego.M...')`、复制 `Keychains/ /Library/Keychains/`、`sudo_stdin_privesc` 与硬编码回传点 `hxxp://40[.]87[.]56[.]192/calisto/upload.php?username=`。
- **对评审委员会的机制启示**：清晰串联“假杀毒安装向导骗开机密码 → `sudo` 提权 → 绕过 UI 交互直接向 TCC 写库自授辅助功能”完整权限越权链。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_tcc_database_tampering`, `macos_fake_av_installer`, `macos_keychain_theft`, `macos_sudo_privesc`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_intego_antivirus_installer_admin_pwd_lure`
- **对抗规避手法（`evasion_techniques`）**：`direct_sqlite_tcc_db_accessibility_insert`, `sudo_stdin_privesc`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
