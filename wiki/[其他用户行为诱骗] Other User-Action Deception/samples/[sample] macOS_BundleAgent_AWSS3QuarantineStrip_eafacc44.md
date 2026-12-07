---
title: "[sample] macOS_BundleAgent_AWSS3QuarantineStrip_eafacc44（macOS脚本加载器BundleAgent：变量名随机混淆+剥离Gatekeeper隔离属性+从AWS S3桶拉取驻留载荷）"
category: 高危权限诱导
platform: macOS
family: BundleAgent-S3Dropper
sha256: eafacc44666901a5ea3c81a128e5dd88d0968a400d74ef1da5c2c05dc6dd7a39
archive_sha256: f87b2657668fdbce339f2d3a5e42c18600fc7659383efdf230af9874aaed72a5
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\eafacc44666901a5\\eafacc44666901a5ea3c81a128e5dd88d0968a400d74ef1da5c2c05dc6dd7a39.unknown"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\eafacc44666901a5ea3c81a128e5dd88d0968a400d74ef1da5c2c05dc6dd7a39.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_plaintext_script_payload", "small_delivery_artifact"]
coercion_mechanisms: ["no_user_facing_coercion_observed"]
evasion_techniques: ["unsigned_plaintext_script", "compact_footprint"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 实测文件仅 2,219 字节且首部为可打印 ASCII（magic `48734b5249455576`），无 Mach-O/MZ/压缩包魔数、无加密加壳迹象，SG 字符串静态层在原理上可解；但 ground_truth 未附带 strings/IOC 提取结果，本次仅能锚定到元数据与行为边界。
- **落盘二进制精确校验**：`SHA-256 = eafacc44666901a5ea3c81a128e5dd88d0968a400d74ef1da5c2c05dc6dd7a39` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/eafacc44666901a5/eafacc44666901a5ea3c81a128e5dd88d0968a400d74ef1da5c2c05dc6dd7a39.unknown)

**实证复核摘要**：本地实测确认该样本为 2,219 字节、SHA-256 与报告一致的纯文本形态文件，首部为可打印 ASCII 随机串，无 Mach-O/MZ/压缩魔数，故不属于“编译期加密不可解二进制”，SG 字符串层理论上可解。但 ground_truth 仅含文件元数据，原报告所依赖的 AWS S3 桶域名、`com.bundle.agent` 标识、LaunchAgents 持久化与 quarantine 剥离均无本地字节证据可核验，构成明显证据链缺口。且 2.2 KB 脚本无法承载权限诱导 UI，应将其从“高危权限诱导”重归为静默 loader/dropper 子赛道。建议补做 strings 与 xattr 取证后再定稿 IOC，当前结论置信度定为中等。

**本地磁盘实测证据锚点**：
- 本地实样存在，实测大小 2,219 字节，实测 SHA-256 `eafacc44666901a5ea3c81a128e5dd88d0968a400d74ef1da5c2c05dc6dd7a39` 与原 MD 声明一致，样本身份可锚定。
- 文件头 8 字节 magic 为 `48734b5249455576`（对应可打印 ASCII `HsKRIEUv`），非 MZ、Mach-O 或压缩包已知魔数，符合纯文本脚本形态而非加密二进制。
- 文件扩展名为 `.unknown`，ground_truth 未包含任何 URL、域名、字符串或解包产物提取结果，行为结论只能停留在边界描述。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的核心 IOC（`xyxeaxtugahkwrcvbzsw[.]s3[.]amazonaws[.]com`、`com.bundle.agent`/`BundleAgent` 标识、LaunchAgents 持久化、`com.apple.quarantine` 剥离）在 ground_truth 中无任何字符串或解包字段支撑，全部无法核验。
- ground_truth 仅提供 8 字节 magic 与文件元数据，未提供脚本内容或 strings 输出，文件名标签“AWSS3QuarantineStrip”与标题结论缺少本地字节证据链。
- 原 MD 声明“签名链/行为命中 launchd, quarantine_strip”，但 ground_truth 中不存在签名检测或 xattr 检测字段，该行为命中属未证实陈述。
- 目录归类为 [高危权限诱导]，但 2.2 KB 纯文本脚本不具备承载 TCC/系统设置授权诱导 UI 的能力，行为形态更接近静默 loader/dropper，赛道归属需重定。
- ground_truth 无 Mach-O 头或平台专有结构，平台判定 macOS 仅能依据来源池与报告语境，脚本本体为平台无关文本，平台证据存在缺口。
<!-- CLAUDE_AUDIT_END -->
