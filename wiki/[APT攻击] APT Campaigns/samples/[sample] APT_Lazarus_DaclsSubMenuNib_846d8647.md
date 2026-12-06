---
title: "[sample] APT_Lazarus_DaclsSubMenuNib_846d8647（朝鲜Lazarus重打包TinkaOTP将跨平台后门藏于界面资源SubMenu.nib）"
category: APT攻击
platform: macOS
family: Dacls
sha256: 846d8647d27a0d729df40b13a644f3bffdc95f6d0e600f2195c85628d59f1dc6
archive_sha256: c4833f2df029efe1a93aa82860c1e927a613282455f58e363143fdda85ff2acd
first_seen: ObjectiveSee_Archive
parent_event: "[[[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Dacls.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Dacls.zip"
attack_surface: ["macos_trojanized_2fa_app", "macos_apt_implant"]
coercion_mechanisms: ["fake_tinkaotp_2fa_authenticator_dmg_lure"]
evasion_techniques: ["nib_ui_resource_macho_disguise", "launchd_persistence", "cross_platform_modular_rat"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, Dacls]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] APT_Lazarus_DaclsSubMenuNib_846d8647（朝鲜Lazarus重打包TinkaOTP将跨平台后门藏于界面资源SubMenu.nib）

> **一句话核心结论**：真实 Objective-See `Dacls.zip` 实测样本（`SubMenu.nib`，`846d8647d27a`，6.7 MB 归档），朝鲜 Lazarus 将开源两步验证器重打包为 `TinkaOTP` 并把核心 x86_64 C++ 远控二进制伪装成 macOS 界面布局文件 `SubMenu.nib` 躲避粗放扫描。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `846d8647d27a0d729df40b13a644f3bffdc95f6d0e600f2195c85628d59f1dc6` |
| 归档包 SHA-256 / 体积 | `c4833f2df029efe1a93aa82860c1e927a613282455f58e363143fdda85ff2acd` / `6,708,413` 字节（含 `3` 项） |
| 威胁家族 / 平台 / 来源池 | **Dacls** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）]] |
| 归档内核心路径 | `Dacls/SubMenu.nib` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `launchd_persist` |
| 本地实体归档路径（密码 `infect3d`） | [Dacls.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Dacls.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Dacls.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **UI 布局文件后缀伪装原生后门**：名为 `SubMenu.nib` 实为标准 x86_64 Mach-O 可执行文件，命中 `launchd_persist` 并含密码处理与模块化远控插件加载逻辑。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_trojanized_2fa_app`, `macos_apt_implant`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_tinkaotp_2fa_authenticator_dmg_lure`
- **对抗规避手法（`evasion_techniques`）**：`nib_ui_resource_macho_disguise`, `launchd_persistence`, `cross_platform_modular_rat`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
