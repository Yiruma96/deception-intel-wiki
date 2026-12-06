---
title: "[sample] OSX_VSearch_PirritPersist_008cc1f4（39KB极简VSearch/Pirrit守护载荷：搜索广告诱骗提权植入持久化流量劫持）"
category: 高危权限诱导
platform: macOS
family: OSX.VSearch
sha256: 008cc1f4dcd6db615f7cdf02039aefcff60913e057bbbaeb0fed75a39440f912
archive_sha256: d9d068f4916782b1f4c4389038bc9f03f047cef24bc01670e87f5e5fc08a5980
first_seen: ObjectiveSee_Archive
parent_event: "[[[事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\VSearch (Pirrit).zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\VSearch (Pirrit).zip"
attack_surface: ["macos_installer_admin_coercion", "macos_privileged_helper_persist"]
coercion_mechanisms: ["fake_media_player_installer_admin_lure"]
evasion_techniques: ["compact_39kb_daemon", "launchd_persistence", "remote_tracking_and_payload_fetch"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 高危权限诱导, OSX.VSearch]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] OSX_VSearch_PirritPersist_008cc1f4（39KB极简VSearch/Pirrit守护载荷：搜索广告诱骗提权植入持久化流量劫持）

> **一句话核心结论**：真实 Objective-See `VSearch (Pirrit).zip` 实测守护进程（`008cc1f4dcd6`，39 KB），经搜索推广假影音安装器骗取管理员密码落地后以 LaunchDaemons/Agents 持久化，持续回传浏览轨迹至 `t[.]trkitok[.]com` 并拉取二阶段劫持脚本。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `008cc1f4dcd6db615f7cdf02039aefcff60913e057bbbaeb0fed75a39440f912` |
| 归档包 SHA-256 / 体积 | `d9d068f4916782b1f4c4389038bc9f03f047cef24bc01670e87f5e5fc08a5980` / `39,404` 字节（含 `2` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.VSearch** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案]] |
| 归档内核心路径 | `VSearch (Pirrit)/VSearch` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `launchd_persist, remote_stage_fetch` |
| 本地实体归档路径（密码 `infect3d`） | [VSearch (Pirrit).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/VSearch (Pirrit).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\VSearch (Pirrit).zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **轻量持久化流量劫持架构**：39 KB 无签名 C++ Mach-O 同时命中 `launchd_persist` 与 `remote_stage_fetch`，硬编码跟踪回传端点 `hxxp://t[.]trkitok[.]com/track/slog?mid=` 与 `/track/surl?mid=`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_installer_admin_coercion`, `macos_privileged_helper_persist`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_media_player_installer_admin_lure`
- **对抗规避手法（`evasion_techniques`）**：`compact_39kb_daemon`, `launchd_persistence`, `remote_tracking_and_payload_fetch`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
