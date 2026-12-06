---
title: "[sample] macOS_BundleAgent_AWSS3QuarantineStrip_eafacc44（macOS脚本加载器BundleAgent：变量名随机混淆+剥离Gatekeeper隔离属性+从AWS S3桶拉取驻留载荷）"
category: 高危权限诱导
platform: macOS
family: BundleAgent-S3Dropper
sha256: eafacc44666901a5ea3c81a128e5dd88d0968a400d74ef1da5c2c05dc6dd7a39
archive_sha256: f87b2657668fdbce339f2d3a5e42c18600fc7659383efdf230af9874aaed72a5
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\eafacc44666901a5\eafacc44666901a5ea3c81a128e5dd88d0968a400d74ef1da5c2c05dc6dd7a39.unknown"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\eafacc44666901a5ea3c81a128e5dd88d0968a400d74ef1da5c2c05dc6dd7a39.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_obfuscated_shell_s3_dropper
  - macos_launchagent_persistence
coercion_mechanisms:
  - fake_bundle_agent_updater_script_lure
evasion_techniques:
  - randomized_20char_shell_variable_obfuscation
  - aws_s3_bucket_stage_hosting
  - quarantine_xattr_strip_plus_launchd
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Phexia与新一代macOS窃密木马强杀终端分析工具后调用tccutil清空隐私历史逼迫重弹TCC授权窗窃密案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
---

# [sample] macOS_BundleAgent_AWSS3QuarantineStrip_eafacc44（macOS脚本加载器BundleAgent：变量名随机混淆+剥离Gatekeeper隔离属性+从AWS S3桶拉取驻留载荷）

> **一句话画像**：2.2 KB 随机变量混淆 macOS Shell 投放脚本（定义 `com.bundle.agent` / `BundleAgent`）：使用 20 位随机大小写变量名隐匿配置，从合法 **AWS S3 存储桶（`xyxeaxtugahkwrcvbzsw[.]s3[.]amazonaws[.]com`）** 拉取载荷、剥离 `com.apple.quarantine` 隔离标记并配置 `LaunchAgents` 持久化。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `eafacc44666901a5ea3c81a128e5dd88d0968a400d74ef1da5c2c05dc6dd7a39` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `BundleAgent-S3Dropper` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样与归档均已永久落盘） |
| 载荷形态 / 体积 | `Script` / `2,219` 字节 |
| 签名链 / 行为命中 | `无签名/脚本` (`id=N/A`) / `launchd, quarantine_strip` |
| 本地解包实体路径 | [eafacc44666901a5ea3c81a128e5dd88d0968a400d74ef1da5c2c05dc6dd7a39.unknown](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/eafacc44666901a5/eafacc44666901a5ea3c81a128e5dd88d0968a400d74ef1da5c2c05dc6dd7a39.unknown) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\eafacc44666901a5\eafacc44666901a5ea3c81a128e5dd88d0968a400d74ef1da5c2c05dc6dd7a39.unknown`) |
| 本地加密归档包（密码 `infected`） | [eafacc44666901a5ea3c81a128e5dd88d0968a400d74ef1da5c2c05dc6dd7a39.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/eafacc44666901a5ea3c81a128e5dd88d0968a400d74ef1da5c2c05dc6dd7a39.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\eafacc44666901a5ea3c81a128e5dd88d0968a400d74ef1da5c2c05dc6dd7a39.zip`) |
| 挂载主事件档案 | [[[事件] Phexia与新一代macOS窃密木马强杀终端分析工具后调用tccutil清空隐私历史逼迫重弹TCC授权窗窃密案]] |

## 2. 实际攻击手法与静态逆向实证

- **云存储桶（AWS S3）+ 剥离隔离标记实证**：利用顶级公有云对象存储规避域名黑名单，依靠 `HSDR` 监控脚本剥离 `quarantine` 并写 `LaunchAgents` 截断。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_obfuscated_shell_s3_dropper, macos_launchagent_persistence`
  - 诱导/胁迫机制：`fake_bundle_agent_updater_script_lure`
  - 规避与对抗特征：`randomized_20char_shell_variable_obfuscation, aws_s3_bucket_stage_hosting, quarantine_xattr_strip_plus_launchd`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。
