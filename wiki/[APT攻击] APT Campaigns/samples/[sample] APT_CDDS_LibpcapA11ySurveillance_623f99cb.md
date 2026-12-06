---
title: "[sample] APT_CDDS_LibpcapA11ySurveillance_623f99cb（定向macOS监控框架集成libpcap抓包+辅助功能+屏幕击键采集）"
category: APT攻击
platform: macOS
family: OSX.CDDS
sha256: 623f99cbe20af8b79cbfea7f485d47d3462d927153d24cac4745d7043c15619a
archive_sha256: 537d77fcb6364f8f156f6febc07acb3a5540faf0279a3422e80178caf0e97085
first_seen: ObjectiveSee_Archive
parent_event: "[[[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CDDS.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CDDS.zip"
attack_surface: ["macos_apt_implant", "macos_tcc_a11y_abuse", "macos_screen_capture", "macos_network_sniffing"]
coercion_mechanisms: ["targeted_apt_implant_deployment"]
evasion_techniques: ["libpcap_packet_capture_linking", "launchd_persistence", "apnic_external_ip_recon"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, OSX.CDDS]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] APT_CDDS_LibpcapA11ySurveillance_623f99cb（定向macOS监控框架集成libpcap抓包+辅助功能+屏幕击键采集）

> **一句话核心结论**：真实 Objective-See `CDDS.zip` 实测定向间谍二进制 `client`（`623f99cbe20a`，4.67 MB 归档），动态链接 `libpcap.A.dylib` 网络抓包库，同时集成 `a11y_ax_api`、`screen_or_key_capture`、`launchd_persist` 与公网 IP 探测（`cgi1[.]apnic[.]net`）。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `623f99cbe20af8b79cbfea7f485d47d3462d927153d24cac4745d7043c15619a` |
| 归档包 SHA-256 / 体积 | `537d77fcb6364f8f156f6febc07acb3a5540faf0279a3422e80178caf0e97085` / `4,675,001` 字节（含 `9` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.CDDS** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动]] |
| 归档内核心路径 | `CDDS/client` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `a11y_ax_api, launchd_persist, remote_stage_fetch, screen_or_key_capture` |
| 本地实体归档路径（密码 `infect3d`） | [CDDS.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/CDDS.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CDDS.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **网络嗅探 + UI 监控双轨间谍体**：无签名 x86_64 C++ 植入体同时链接 `libpcap.A.dylib` 与触发辅助功能/截屏采集，对高敏终端实现端到端通信与屏幕双维度监控。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_apt_implant`, `macos_tcc_a11y_abuse`, `macos_screen_capture`, `macos_network_sniffing`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`targeted_apt_implant_deployment`
- **对抗规避手法（`evasion_techniques`）**：`libpcap_packet_capture_linking`, `launchd_persistence`, `apnic_external_ip_recon`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
