---
title: "[sample] DigitStealer_CloudflareLedger_498d271d（839KB AppleScript八维窃密+Cloudflare Pages托管Ledger钱包调包脚本）"
category: 密码框诱导
platform: macOS
family: DigitStealer
sha256: 498d271d695e424bfd7f9ad1ead187ef0ac62fa8908c6e1f239db495371ff237
archive_sha256: 9e50bc286877d27523438ce6e077d818f5a5123922036016e41030bb9c7fab50
first_seen: ObjectiveSee_Archive
parent_event: "[[[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\DigitStealer.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\DigitStealer.zip"
attack_surface: ["macos_fake_password_dialog", "macos_hardware_wallet_app_replacement", "macos_keychain_theft"]
coercion_mechanisms: ["infinite_password_try_again_dialog", "live_dscl_password_verification", "trojanized_ledger_seed_trap"]
evasion_techniques: ["cloudflare_pages_multi_stage_aspx_urls", "launchd_persistence"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, DigitStealer]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] DigitStealer_CloudflareLedger_498d271d（839KB AppleScript八维窃密+Cloudflare Pages托管Ledger钱包调包脚本）

> **一句话核心结论**：真实 Objective-See `DigitStealer.zip` 实测 `1ststage.scpt`（`498d271d695e`），一次性命中 8 项高危行为：弹出单按钮 `OK` 隐藏密码框并遇错循环提示 `password. Please try again:` 经 `dscl` 核验，同时将 `ledgerScriptURL` 等多阶段载荷全数托管于 Cloudflare `*.pages[.]dev/*.aspx`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `498d271d695e424bfd7f9ad1ead187ef0ac62fa8908c6e1f239db495371ff237` |
| 归档包 SHA-256 / 体积 | `9e50bc286877d27523438ce6e077d818f5a5123922036016e41030bb9c7fab50` / `839,135` 字节（含 `9` 项） |
| 威胁家族 / 平台 / 来源池 | **DigitStealer** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包]] |
| 归档内核心路径 | `DigitStealer/1ststage.scpt` |
| 载荷形态 | `Script/Text` (`DigitStealer/1ststage.scpt`) |
| 静态命中行为特征 | `app_data_harvest, browser_or_wallet_theft, dscl_pwd_verify, keychain_theft, launchd_persist, osascript, osascript_hidden_pwd_dialog, remote_stage_fetch` |
| 本地实体归档路径（密码 `infect3d`） | [DigitStealer.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/DigitStealer.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\DigitStealer.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **无取消单按钮密码框实证**：源码明文检出 `display dialog promptFirst default answer "" with hidden answer buttons {"OK"} default button` 及错误重试串 `"password. Please try again:"`，配合 `dscl_pwd_verify` 强迫用户输入真实开机密码。
- **合法静态云托管硬件钱包调包**：将 `ledgerScriptURL` 及多组载荷端点伪装成 `.aspx` 文件托管于 `67e5143a9ca7d2240c137ef80f2641d6[.]pages[.]dev`，实现高隐蔽 Ledger 硬件钱包替换。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_fake_password_dialog`, `macos_hardware_wallet_app_replacement`, `macos_keychain_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`infinite_password_try_again_dialog`, `live_dscl_password_verification`, `trojanized_ledger_seed_trap`
- **对抗规避手法（`evasion_techniques`）**：`cloudflare_pages_multi_stage_aspx_urls`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
