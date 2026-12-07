---
title: "[sample] OSX_BirdMiner_AntiActivityMonitor_904ad9bc（盗版Ableton安装器藏QEMU挖矿+检测Activity Monitor自动卸载隐身脚本）"
category: 高危权限诱导
platform: macOS
family: OSX.BirdMiner
sha256: 9f8dba1cea7c8a4d7701a6a3e2d826202ba7e00e30e9c836c734ad6842b8cb5e
archive_sha256: 8b66c31cc54ba92477bd59abb5a9ec2a2ec22afb8851b6a3aabe3d61849b6b76
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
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
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_gatekeeper_dmg_bypass
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "Gatekeeper·DMG侧载安装绕过"
harmony_demo_mapping: "黑G·侧载安装绕过：在鸿蒙 PC 上以「盗版 Ableton 安装器」为外壳，模拟未签名 HAP 的侧载安装，引导用户关闭纯净模式或允许未知来源，随后注册等效的 LaunchDaemon 后台服务；同时还原「任务管理器探针」——检测到 Activity Monitor 等效系统监控进程，就立即卸载后台挖矿服务实现隐身。"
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

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`Gatekeeper·DMG侧载安装绕过`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_gatekeeper_dmg_bypass`）
- **对应鸿蒙 PC 模拟目标**：黑G·侧载安装绕过：在鸿蒙 PC 上以「盗版 Ableton 安装器」为外壳，模拟未签名 HAP 的侧载安装，引导用户关闭纯净模式或允许未知来源，随后注册等效的 LaunchDaemon 后台服务；同时还原「任务管理器探针」——检测到 Activity Monitor 等效系统监控进程，就立即卸载后台挖矿服务实现隐身。
- **界面诱骗规格（UI 复现要素）**：①外层载体：盗版 Ableton Live 安装器窗口，图标与标题仿 Ableton 品牌安装向导 [档案记录/同族参考，外层安装器未进入 deep_gt，无静态字节]；②绕过引导：随包图文教程教用户右键→打开，或前往「系统设置→隐私与安全性→仍要打开」以绕过 Gatekeeper 安装未签名包 [档案记录：coercion_mechanisms=pirated_ableton_open_anyway_manual_guide，非字节直出]；③诱骗文案原文：无实测值（pt_dossier.sanitized_dialogs 与 tcc_strings 均为空，mapped_behaviors 虽列行为1A，但无任何弹窗字符串可引用）[静态边界]；④按钮设计：安装向导「继续/安装」+ 系统 Gatekeeper「仍要打开」；⑤内层脚本零 UI：实测不弹密码框、不弹任何对话框，全程后台静默 [实测字节]。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 用户从盗版软件渠道下载 Ableton Live 破解安装包（BirdMiner.zip，catalog OS-009，Malwarebytes 2019-06 归档），外层安装器将恶意 LaunchDaemon com[.]unshavedly[.]plist 与 /usr/local/bin 下的 QEMU（arachnoidal）及矿工程序（essentia）植入系统。
- Step 2 (身份伪装/绕过): 安装包未签名，投递方附带「仍要打开/右键打开」图文指引，诱导用户手动绕过 Gatekeeper 完成 DMG·PKG 侧载——这是本样本归入高危权限诱导的核心诱骗点 [档案记录，外层安装器未进入 deep_gt，无静态字节]。
- Step 3 (诱骗界面与交互): 外层安装器界面模仿 Ableton 安装向导以降低用户戒心 [同族/档案参考]；内层 payload 为 276 字节纯 bash 脚本（tonsillith），实测不弹任何窗口、不索要密码，安装完成后全程无感运行。
- Step 4 (关键系统API/命令调用): [实测字节] 脚本先用 pgrep "Activity Monitor" 探测系统监视器；命中则执行 launchctl unload -w /Library/LaunchDaemons/com[.]unshavedly[.]plist 主动卸载自身隐身；未命中则以 HVF 硬件加速启动 QEMU：/usr/local/bin/arachnoidal -m 3G -accel hvf,thread=multi -smp cpus=2 --cpu host /usr/local/bin/essentia -display none。
- Step 5 (窃密/持久化/外传): 无用户数据窃密；持久化依赖已注册的 LaunchDaemon，外传内容为挖矿算力收益而非凭据；anti-Activity Monitor 分支确保人工排查时矿机服务即时下线隐身，形成「检测即消失」的防御性规避。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- text_preview 字节直出：pgrep "Activity Monitor" 与 if [ $? -eq 0 ] 判定分支，构成检测系统活动监视器的反监控探针
- text_preview 字节直出：launchctl unload -w /Library/LaunchDaemons/com[.]unshavedly[.]plist，检测命中后卸载自身 LaunchDaemon 实现隐身
- text_preview 字节直出：/usr/local/bin/arachnoidal -m 3G -accel hvf,thread=multi -smp cpus=2 --cpu host /usr/local/bin/essentia -display none，QEMU HVF 加速启动 3G 内存 Linux 矿工环境
- pt_dossier：catalog_id=OS-009、archive_name=BirdMiner.zip、match_type=archive_name_match，has_lsuielement=false、has_system_masquerade=false（据此排除行为5系统马甲）

> **静态 vs 动态边界诚实声明**：内层脚本的反监控探针、launchctl 自卸载与 QEMU 挖矿命令均由 deep_gt 明文字节直接证实；但 deep_gt 中 macho/dmg/xar_pkg 均为 null，外层安装器界面、Gatekeeper「仍要打开」指引及任何弹窗原文无法静态读出，相关环节已按 pt_dossier 档案记录与 Malwarebytes 2019 家族报告标注 [档案记录]/[同族参考]，未把同族行为冒充为字节直出。
<!-- HARMONYOS_REPRO_END -->
