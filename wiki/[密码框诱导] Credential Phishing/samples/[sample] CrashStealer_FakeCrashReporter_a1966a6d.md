---
title: "[sample] CrashStealer_FakeCrashReporter_a1966a6d（15.4MB ARM64窃密器Ad-Hoc伪造com.apple.crashreporter冒充系统崩溃报告进程）"
category: 密码框诱导
platform: macOS
family: CrashStealer
sha256: a1966a6d6f54a025f30d55571d21d6537977ca73ffa734c13494b9c806cd7007
archive_sha256: 7573484e8d7ddd6b8a36641c9ffb4d3f038c400c88b2a8c44461ff5bfca28aa6
first_seen: ObjectiveSee_Archive
parent_event: "[[[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CrashStealer.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CrashStealer.zip"
attack_surface: ["macos_native_stealer_binary", "macos_browser_credential_theft"]
coercion_mechanisms: ["apple_crashreporter_process_impersonation"]
evasion_techniques: ["spoofed_com_apple_crashreporter_adhoc_id", "15mb_arm64_bloated_binary"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, CrashStealer]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] CrashStealer_FakeCrashReporter_a1966a6d（15.4MB ARM64窃密器Ad-Hoc伪造com.apple.crashreporter冒充系统崩溃报告进程）

> **一句话核心结论**：真实 Objective-See `CrashStealer.zip` 实测 ARM64 窃密二进制（`CrashReporter`，`a1966a6d6f54`，15.4 MB），在 Ad-Hoc 临时签名中冒用苹果核心系统服务名 `com.apple.crashreporter` 却无任何 Apple 证书链，链接 `AppKit`/`CoreGraphics` 窃取浏览器与钱包凭据。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `a1966a6d6f54a025f30d55571d21d6537977ca73ffa734c13494b9c806cd7007` |
| 归档包 SHA-256 / 体积 | `7573484e8d7ddd6b8a36641c9ffb4d3f038c400c88b2a8c44461ff5bfca28aa6` / `15,430,091` 字节（含 `3` 项） |
| 威胁家族 / 平台 / 来源池 | **CrashStealer** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包]] |
| 归档内核心路径 | `CrashStealer/CrashReporter` |
| Mach-O 架构 / 签名链 | `arm64` / `Ad-Hoc 临时签名` (`id=com.apple.crashreporter`) |
| 静态命中行为特征 | `browser_or_wallet_theft` |
| 本地实体归档路径（密码 `infect3d`） | [CrashStealer.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/CrashStealer.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CrashStealer.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **苹果核心诊断进程强冒名**：CodeDirectory 直接声明 `com.apple.crashreporter`（`adhoc=True, certs=[]`），文件体积膨胀至 15.4 MB，静态命中 `browser_or_wallet_theft`，再次验证对 `com.apple.*` 前缀执行签名链硬绑定校验的高 ROI 价值。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_browser_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`apple_crashreporter_process_impersonation`
- **对抗规避手法（`evasion_techniques`）**：`spoofed_com_apple_crashreporter_adhoc_id`, `15mb_arm64_bloated_binary`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
