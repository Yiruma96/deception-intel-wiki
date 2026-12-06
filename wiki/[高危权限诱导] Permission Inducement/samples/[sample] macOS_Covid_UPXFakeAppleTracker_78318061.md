---
title: "[sample] macOS_Covid_UPXFakeAppleTracker_78318061（SentinelOne披露OSX.Covid 704KB UPX加壳样本：借疫情热点冒充苹果官方组件投毒macOS）"
category: 高危权限诱导
platform: macOS
family: OSX.Covid
sha256: 7831806172857a563d7b4789acddc98fc11763aaf3cedf937630b4a9dce31419
archive_sha256: 809631d5c1dfd10a9e185e7ca312eeddcdb46b3ba4afa60ab8cb61accbf3a5fa
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7831806172857a56\covid"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Covid.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_pandemic_theme_upx_trojan
coercion_mechanisms:
  - fake_apple_covid_health_update_lure
evasion_techniques:
  - upx_packed_704kb_unsigned_x86_64_macho
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] PyStealer采用临时签名将macOS窃密应用捆绑包伪装成PDF文档诱导点击越过安全警告运行案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
---

# [sample] macOS_Covid_UPXFakeAppleTracker_78318061（SentinelOne披露OSX.Covid 704KB UPX加壳样本：借疫情热点冒充苹果官方组件投毒macOS）

> **一句话画像**：SentinelOne 前线披露的 704 KB 无签名 UPX 加壳样本 `OSX.Covid`：趁全球公共卫生热点冒充苹果相关疫情工具分发，通过 UPX 壳压缩隐藏真实载荷特征。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `7831806172857a563d7b4789acddc98fc11763aaf3cedf937630b4a9dce31419` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.Covid` |
| 样本来源池 | `ObjectiveSee_Local`（实样与归档均已永久落盘） |
| 载荷内路径 / 形态 / 体积 | `Covid/covid` / `Mach-O x86_64` / `704,528` 字节 |
| 签名链 / 行为命中 | `无签名` (`id=N/A`) / `archive_or_packed` |
| 本地解包实体路径 | [covid](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7831806172857a56/covid) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7831806172857a56\covid`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [Covid.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Covid.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Covid.zip`) |
| 挂载主事件档案 | [[[事件] PyStealer采用临时签名将macOS窃密应用捆绑包伪装成PDF文档诱导点击越过安全警告运行案]] |

## 2. 实际攻击手法与静态逆向实证

- **热点事件诱饵 + UPX 无签名壳实证**：与 Android 端 `Coronavirus Finder`（`cdae6402`）形成跨端热点社会工程学对照。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_pandemic_theme_upx_trojan`
  - 诱导/胁迫机制：`fake_apple_covid_health_update_lure`
  - 规避与对抗特征：`upx_packed_704kb_unsigned_x86_64_macho`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。
