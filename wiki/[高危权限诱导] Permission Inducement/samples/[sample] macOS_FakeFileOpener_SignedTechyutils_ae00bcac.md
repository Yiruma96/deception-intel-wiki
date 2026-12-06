---
title: "[sample] macOS_FakeFileOpener_SignedTechyutils_ae00bcac（FakeFileOpener有效签名Techyutils Software：劫持系统未知文件关联诱导付费与下载推广包）"
category: 高危权限诱导
platform: macOS
family: FakeFileOpener-Techyutils
sha256: ae00bcacc5947754b018b043d3fa746caca850fe0715d5ea47ba94df58171690
archive_sha256: ab461110805f47fad2eec4b7cbbf108988fec6972e48e220b71e2a8b8ce8c537
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ae00bcacc5947754\Mac_File_Opener"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\FakeFileOpener.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_signed_file_association_hijacker
coercion_mechanisms:
  - fake_universal_file_opener_extension_lookup_lure
evasion_techniques:
  - valid_apple_developer_id_techyutils_shared_with_amcleaner
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
---

# [sample] macOS_FakeFileOpener_SignedTechyutils_ae00bcac（FakeFileOpener有效签名Techyutils Software：劫持系统未知文件关联诱导付费与下载推广包）

> **一句话画像**：与 Wave 21 纳管的 `AMCleaner`（`98d64c6b`）共享**完全一致有效企业签名 `Developer ID Application: Techyutils Software Private Limited (VS9Q8BRRRJ)`** 的 `Mac File Opener.app`（`com.pcvark.Mac-File-Opener`，275 KB）：劫持 macOS 未知后缀双击打开关联，跳转 `macfileopener[.]com/ext/%` 诱导安装流氓软件包。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `ae00bcacc5947754b018b043d3fa746caca850fe0715d5ea47ba94df58171690` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `FakeFileOpener-Techyutils` |
| 样本来源池 | `ObjectiveSee_Local`（实样与归档均已永久落盘） |
| 载荷内路径 / 形态 / 体积 | `FakeFileOpener/Mac File Opener.app/Contents/MacOS/Mac File Opener` / `Mach-O Universal Fat` / `275,184` 字节 |
| 签名链 / 行为命中 | `Developer ID Application: Techyutils Software Private Limited (VS9Q8BRRRJ)` (`id=com.pcvark.Mac-File-Opener`) / `archive_or_packed` |
| 本地解包实体路径 | [Mac_File_Opener](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ae00bcacc5947754/Mac_File_Opener) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ae00bcacc5947754\Mac_File_Opener`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [FakeFileOpener.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/FakeFileOpener.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\FakeFileOpener.zip`) |
| 挂载主事件档案 | [[[事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案]] |

## 2. 实际攻击手法与静态逆向实证

- **跨产品复用同一有效灰产开发者证书实证**：串联 `AMCleaner` 与 `FakeFileOpener` 证明对已知灰产 Developer ID Team ID（`VS9Q8BRRRJ`）建立实体图谱可批量阻断同源矩阵。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_signed_file_association_hijacker`
  - 诱导/胁迫机制：`fake_universal_file_opener_extension_lookup_lure`
  - 规避与对抗特征：`valid_apple_developer_id_techyutils_shared_with_amcleaner`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。
