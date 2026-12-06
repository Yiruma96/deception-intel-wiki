---
title: "[sample] macOS_OpinionSpy_TrojanScreensaver_44822284（OSX.OpinionSpy捆绑7art_Crystal_Clock屏保安装器：IzPack Java向导骗输管理员密码root驻留监控）"
category: 高危权限诱导
platform: macOS
family: OSX.OpinionSpy
sha256: 44822284028559f86555e505bd08dfc4b1ae526a929ac4688feb1528456ddf81
archive_sha256: 4d2b851ff4888733efbbb5a9c35e1afe04d0bba9617145841fa8bc39773dca08
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\44822284028559f8\JavaApplicationStub"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\OpinionSpy (Premier Opinion).zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_trojanized_free_screensaver_installer
  - macos_root_browser_traffic_interception
coercion_mechanisms:
  - free_crystal_clock_screensaver_izpack_wizard_lure
evasion_techniques:
  - universal_fat_javaapplicationstub_izpack_bundle
  - silent_root_browser_traffic_mitm
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] OSX.OpinionSpy捆绑数十款免费Mac屏幕保护程序诱导安装输入管理员密码以root驻留注入浏览器案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
---

# [sample] macOS_OpinionSpy_TrojanScreensaver_44822284（OSX.OpinionSpy捆绑7art_Crystal_Clock屏保安装器：IzPack Java向导骗输管理员密码root驻留监控）

> **一句话画像**：Intego 披露的经典捆绑式间谍软件 `OSX.OpinionSpy` 实样（`7art_Crystal_Clock.app` / `IzPack`，64.5 KB Universal Fat `JavaApplicationStub`）：寄生数十款免费屏保程序并在安装向导索取管理员密码后以 root 权限常驻后台，全面注入并截取 Safari/Firefox/iChat 浏览与加密登录流量。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `44822284028559f86555e505bd08dfc4b1ae526a929ac4688feb1528456ddf81` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.OpinionSpy` |
| 样本来源池 | `ObjectiveSee_Local`（实样与归档均已永久落盘） |
| 载荷内路径 / 形态 / 体积 | `OpinionSpy (Premier Opinion)/7art_Crystal_Clock.app/Contents/MacOS/JavaApplicationStub` / `Mach-O Universal Fat` / `64,532` 字节 |
| 签名链 / 行为命中 | `无签名` (`id=N/A`) / `archive_or_packed` |
| 本地解包实体路径 | [JavaApplicationStub](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/44822284028559f8/JavaApplicationStub) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\44822284028559f8\JavaApplicationStub`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [OpinionSpy (Premier Opinion).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/OpinionSpy%20(Premier%20Opinion).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\OpinionSpy (Premier Opinion).zip`) |
| 挂载主事件档案 | [[[事件] OSX.OpinionSpy捆绑数十款免费Mac屏幕保护程序诱导安装输入管理员密码以root驻留注入浏览器案]] |

## 2. 实际攻击手法与静态逆向实证

- **免费美化软件捆绑 + Java 安装器提权实证**：验证“小工具美化诱饵索取管理员提权 -> 全量流量窃听”是 macOS 长期高发诱导模式。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_trojanized_free_screensaver_installer, macos_root_browser_traffic_interception`
  - 诱导/胁迫机制：`free_crystal_clock_screensaver_izpack_wizard_lure`
  - 规避与对抗特征：`universal_fat_javaapplicationstub_izpack_bundle, silent_root_browser_traffic_mitm`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。
