---
title: "[sample] APT_APT28_KomplexBinder_2a06f142（APT28 macOS首阶段PDF捆绑加载器Komplex与LaunchAgents持久驻留）"
category: APT攻击
platform: macOS
family: OSX.Komplex
sha256: 2a06f142d87bd9b66621a30088683d6fcec019ba5cc9e5793e54f8d920ab0134
archive_sha256: 015b4b893074795d80a713733068c38dc2f4c22e3e931457f7e6e0556fdca755
first_seen: ObjectiveSee_Archive
parent_event: "[[[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Komplex.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Komplex.zip"
attack_surface: ["macos_trojanized_pdf_app", "macos_apt_implant"]
coercion_mechanisms: ["aerospace_pdf_decoy_double_click_lure"]
evasion_techniques: ["embedded_decoy_pdf_display", "launchd_persistence", "browser_and_system_recon"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, OSX.Komplex]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] APT_APT28_KomplexBinder_2a06f142（APT28 macOS首阶段PDF捆绑加载器Komplex与LaunchAgents持久驻留）

> **一句话核心结论**：真实 Objective-See `Komplex.zip` 实测 APT28 macOS 捆绑器 `binder`（`2a06f142d87b`，1.29 MB），与 Wave 12 剖析的 `XAgent` 组成完整 APT28 macOS 杀伤链——打开真实航天规划 PDF 掩护的同时在后台释放持久后门。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `2a06f142d87bd9b66621a30088683d6fcec019ba5cc9e5793e54f8d920ab0134` |
| 归档包 SHA-256 / 体积 | `015b4b893074795d80a713733068c38dc2f4c22e3e931457f7e6e0556fdca755` / `1,291,257` 字节（含 `3` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.Komplex** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动]] |
| 归档内核心路径 | `Komplex/binder` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `browser_or_wallet_theft, launchd_persist` |
| 本地实体归档路径（密码 `infect3d`） | [Komplex.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Komplex.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Komplex.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **APT28 双阶段链条补全**：无签名 x86_64 Mach-O 链接 `IOKit`/`CoreFoundation`，静态命中 `launchd_persist` 与 `browser_or_wallet_theft`，负责在展示正常诱饵 PDF 的掩护下完成初始落地与持久化。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_trojanized_pdf_app`, `macos_apt_implant`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`aerospace_pdf_decoy_double_click_lure`
- **对抗规避手法（`evasion_techniques`）**：`embedded_decoy_pdf_display`, `launchd_persistence`, `browser_and_system_recon`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
