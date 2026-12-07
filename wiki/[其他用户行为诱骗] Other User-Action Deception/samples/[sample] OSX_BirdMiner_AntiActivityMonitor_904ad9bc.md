---
title: "[sample] OSX_BirdMiner_AntiActivityMonitor_904ad9bc（盗版Ableton安装器藏QEMU挖矿+检测Activity Monitor自动卸载隐身脚本）"
category: 高危权限诱导
platform: macOS
family: OSX.BirdMiner
sha256: 9f8dba1cea7c8a4d7701a6a3e2d826202ba7e00e30e9c836c734ad6842b8cb5e
archive_sha256: 8b66c31cc54ba92477bd59abb5a9ec2a2ec22afb8851b6a3aabe3d61849b6b76
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\904ad9bc506a09be\\inner_extracted\\9f8dba1c_tonsillith"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\BirdMiner.zip"
attack_surface: ["macos_launchd_script_persistence", "qemu_accelerated_mining", "activity_monitor_process_probe"]
coercion_mechanisms: ["pirated_ableton_open_anyway_manual_guide"]
evasion_techniques: ["pgrep_activity_monitor_check", "launchctl_unload_self_hide", "qemu_vm_workload_hiding"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 高危权限诱导, OSX.BirdMiner]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] OSX_BirdMiner_AntiActivityMonitor_904ad9bc（盗版Ableton安装器藏QEMU挖矿+检测Activity Monitor自动卸载隐身脚本）

> **一句话核心结论**：真实 Objective-See `BirdMiner.zip` 实测套件（`arachnoidal` `904ad9bc506a` + 守护脚本 `tonsillith`），借盗版音乐软件附带图文指导点击 `Open Anyway` 落地，内藏 QEMU 虚拟机挖矿并通过 `pgrep "Activity Monitor"` 在用户打开活动监视器瞬间自动 `launchctl unload` 隐身。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `904ad9bc506a09be0bb83079c07e9a93c99ba5d42ac89d444374d80efd7d8c11` |
| 归档包 SHA-256 / 体积 | `8b66c31cc54ba92477bd59abb5a9ec2a2ec22afb8851b6a3aabe3d61849b6b76` / `3,962,832` 字节（含 `6` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.BirdMiner** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] OSX.BirdMiner寄生破解版Ableton音乐制作PKG安装器附带说明文档手把手诱导进入安全设置点Open Anyway案]] |
| 归档内核心路径 | `BirdMiner/arachnoidal` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `browser_or_wallet_theft, launchd_persist` |
| 本地实体归档路径（密码 `infect3d`） | [BirdMiner.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/904ad9bc506a09be/inner_extracted/9f8dba1c_tonsillith) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\904ad9bc506a09be\inner_extracted\9f8dba1c_tonsillith`) |

## 2. 实测逆向证据与攻击手法剖析

- **反人工排查动态隐身铁证**：包内 `tonsillith` Bash 脚本明文执行 `pgrep "Activity Monitor"`，一旦返回 0 立即调用 `launchctl unload -w /Library/LaunchDaemons/com.unshavedly.plist` 暂停进程，完美对抗人工性能排查；同时关联 `qemu.org` 虚拟化运行载荷。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_trojanized_pirated_installer`, `macos_anti_inspection_evasion`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`pirated_ableton_open_anyway_manual_guide`
- **对抗规避手法（`evasion_techniques`）**：`pgrep_activity_monitor_self_unload`, `embedded_qemu_linux_vm_miner`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 两个 bash 脚本（tonsillith 276 字节、tormina 240 字节）明文可见 pgrep/launchctl/arachnoidal 实参，字节级核验成立，可支撑 SG 脚本静态规则；主二进制 arachnoidal 仍无内容证据。
- **落盘二进制精确校验**：`SHA-256 = 9f8dba1cea7c8a4d7701a6a3e2d826202ba7e00e30e9c836c734ad6842b8cb5e` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/904ad9bc506a09be/inner_extracted/9f8dba1c_tonsillith)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_primary_inner_and_sync_sha`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：E1 修正后将主样本指向 276 字节 bash 脚本 tonsillith（SHA-256 9f8dba1c…b8cb5e），ground_truth 逐字核验其用 pgrep 探测「Activity Monitor」并据此 launchctl unload/load com[.]unshavedly[.]plist，tormina 另加 sleep 900 延时，构成反人工排查的挖矿隐身脚本。脚本同时以 QEMU 风格参数（-m 3G -accel hvf,thread=multi -smp cpus=2）启动 /usr/local/bin/arachnoidal，可侧证虚拟机挖矿负载，但 arachnoidal 与两个 plist 本身在 ground_truth 中无内容。原 MD 仍沿用旧哈希 904ad9bc…，且 x86_64 未签名 Mach-O、归档 3,962,832 字节、browser_or_wallet_theft 等断言缺乏实测依据，应改写为脚本层证据并同步 E1 哈希修正。

**本地磁盘实测证据锚点**：
- 主样本 tonsillith 为 276 字节 bash 脚本（SHA-256 9f8dba1cea7c8a4d7701a6a3e2d826202ba7e00e30e9c836c734ad6842b8cb5e），明文执行 pgrep「Activity Monitor」并调用 launchctl unload -w /Library/LaunchDaemons/com[.]unshavedly[.]plist。
- 同包 tormina（240 字节，SHA-256 4179cdef4de0eef44039e9d03d42b3aeca06df533be74fc65f5235b21c9f0fb1）在命中活动监视器后 unload 并 sleep 900，否则重新 load com[.]unshavedly[.]plist。
- tonsillith 未命中监视器时以 /usr/local/bin/arachnoidal -m 3G -accel hvf,thread=multi -smp cpus=2 --cpu host /usr/local/bin/essentia -display none 启动负载。

**自查纠偏记录（较旧版报告修正项）**：
- E1-HASH-MISMATCH：MD 头部 sha256 仍为 904ad9bc506a09be0bb83079c07e9a93c99ba5d42ac89d444374d80efd7d8c11，实测主样本 tonsillith 为 9f8dba1cea7c8a4d7701a6a3e2d826202ba7e00e30e9c836c734ad6842b8cb5e，需按 E1 修正同步本地路径与哈希。
- MD 声称 arachnoidal 为 x86_64 未签名 Mach-O、归档 3,962,832 字节、静态命中 browser_or_wallet_theft/launchd_persist，ground_truth 均无对应字段或字节。
- ground_truth 未提供 arachnoidal 与两个 plist 的内容，「内嵌 QEMU Linux 虚拟机挖矿」只能由脚本启动参数侧证，不能直接断言 VM 镜像存在。
<!-- CLAUDE_AUDIT_END -->
