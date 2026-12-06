---
title: "[sample] macOS_WSClient_AdhocStarhomeBackdoor_0a89ec0e（WSClient 892KB Universal Fat临时签名后门：自更新JSON热拉载荷与LaunchAgents驻留）"
category: 高危权限诱导
platform: macOS
family: WSClient
sha256: 0a89ec0e4fc1e6d8912de2ab492493174918469da02c6173ef26bf588787f595
archive_sha256: 66fa20943532934935b1adb66aa77aaafce6eeac851c8440d01107fbf5c6ea9e
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0a89ec0e4fc1e6d8\WindowServer"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\WSClient.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_adhoc_auto_updating_backdoor
  - macos_launchagent_persistence
coercion_mechanisms:
  - bundled_utility_stealth_agent_install
evasion_techniques:
  - universal_fat_adhoc_wsclient_892kb
  - remote_json_latest_version_stage_fetch
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
---

# [sample] macOS_WSClient_AdhocStarhomeBackdoor_0a89ec0e（WSClient 892KB Universal Fat临时签名后门：自更新JSON热拉载荷与LaunchAgents驻留）

> **一句话画像**：892 KB Universal Fat 临时签名驻留代理 `WSClient`（`codesign_id=wsclient`）：驻留 `LaunchAgents` 并周期性从 `files[.]starhome[.]io/downloads/macos/latest_%s.json` 动态拉取并更新下一阶段载荷，具备跨 Intel/Apple Silicon 双架构运行能力。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `0a89ec0e4fc1e6d8912de2ab492493174918469da02c6173ef26bf588787f595` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `WSClient` |
| 样本来源池 | `ObjectiveSee_Local`（实样与归档均已永久落盘） |
| 载荷内路径 / 形态 / 体积 | `WSClient/WindowServer` / `Mach-O Universal Fat` / `892,120` 字节 |
| 签名链 / 行为命中 | `Ad-Hoc 临时签名` (`id=wsclient`) / `launchd, remote_fetch` |
| 本地解包实体路径 | [WindowServer](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0a89ec0e4fc1e6d8/WindowServer) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0a89ec0e4fc1e6d8\WindowServer`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [WSClient.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/WSClient.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\WSClient.zip`) |
| 挂载主事件档案 | [[[事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案]] |

## 2. 实际攻击手法与静态逆向实证

- **双架构动态 JSON 热更新代理实证**：通过极简更新器把真实恶意模块延迟到云端分发，印证端侧持久化+外联监控的必要性。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_adhoc_auto_updating_backdoor, macos_launchagent_persistence`
  - 诱导/胁迫机制：`bundled_utility_stealth_agent_install`
  - 规避与对抗特征：`universal_fat_adhoc_wsclient_892kb, remote_json_latest_version_stage_fetch`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。
