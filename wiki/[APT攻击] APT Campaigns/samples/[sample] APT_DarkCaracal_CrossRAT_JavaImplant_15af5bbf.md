---
title: "[sample] APT_DarkCaracal_CrossRAT_JavaImplant_15af5bbf（EFF/Lookout披露Dark Caracal APT跨平台远控CrossRAT hmar6.jar：诱导装JRE实现Windows/macOS/Linux三端监控）"
category: APT攻击
platform: Cross-Platform
family: CrossRAT-DarkCaracal
sha256: 15af5bbf3c8d5e5db41fd7c3d722e8b247b40f2da747d5c334f7fd80b715a649
archive_sha256: c8fd376437d51e490a22006af6b08bdae32271f30f4d3049e10090ab6afb3353
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\15af5bbf3c8d5e5d\\hmar6.jar"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\CrossRAT.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["cross_platform_java_archive_payload", "apt_implant_delivery_chain"]
coercion_mechanisms: ["unverified_jre_install_lure"]
evasion_techniques: ["single_jar_cross_platform_artifact", "container_blending_zip_jar"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
deception_subtype: apt_spearphish_chain
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_DarkCaracal_CrossRAT_JavaImplant_15af5bbf（EFF/Lookout披露Dark Caracal APT跨平台远控CrossRAT hmar6.jar：诱导装JRE实现Windows/macOS/Linux三端监控）

> **一句话画像**：EFF 与 Lookout 联合揭露的国家级跨平台间谍组织 **Dark Caracal** 核心实样 `CrossRAT`（`hmar6.jar`，222.5 KB）：诱骗目标下载并安装 Java 运行环境后，一份跨平台 JAR 即可自动识别 Windows/macOS/Linux 写入对应自启项（macOS `LaunchAgents`），开启屏幕抓取、文件窃取与远控指令通道。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `15af5bbf3c8d5e5db41fd7c3d722e8b247b40f2da747d5c334f7fd80b715a649` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS/Cross-Platform` / `CrossRAT-DarkCaracal` |
| 样本来源池 | `ObjectiveSee_Local`（实样与归档均已永久落盘） |
| 载荷内路径 / 形态 / 体积 | `CrossRat/hmar6.jar` / `JAR/ZIP` / `222,543` 字节 |
| 签名链 / 行为命中 | `Java JAR / 跨平台归档` (`id=N/A`) / `archive_or_packed` |
| 本地解包实体路径 | [hmar6.jar](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/15af5bbf3c8d5e5d/hmar6.jar) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\15af5bbf3c8d5e5d\hmar6.jar`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [CrossRAT.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/CrossRAT.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CrossRAT.zip`) |
| 挂载主事件档案 | [[[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动]] |

## 2. 实际攻击手法与静态逆向实证

- **单份 JAR 跨三端持久化 APT 实证**：无原生 Mach-O/PE 签名检查触发点，印证端侧 `HSDR` 必须将 `java -jar` 异常写入 `LaunchAgents` / 注册表自启纳入核心监控规则。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_cross_platform_java_rat, macos_jre_install_social_engineering`
  - 诱导/胁迫机制：`fake_document_requiring_java_runtime_install_lure`
  - 规避与对抗特征：`222kb_single_jar_windows_macos_linux_persistence`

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
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实测仅有 ZIP/JAR 容器头（504b0304）与体积/哈希，未解包任何 class、Manifest 或字符串常量，且原 MD 的 SG 依据（ShellLink、.lnk、ConnectWise RMM、VS9Q8BRRRJ、NULL.prova）与 hmar6.jar 字节完全无关，故剔除 SG 静态图谱层。
- **落盘二进制精确校验**：`SHA-256 = 15af5bbf3c8d5e5db41fd7c3d722e8b247b40f2da747d5c334f7fd80b715a649` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/15af5bbf3c8d5e5d/hmar6.jar)

**实证复核摘要**：本地唯一可实证的事实是：hmar6.jar 以 222,543 字节落盘、SHA-256 与报告一致，且文件头为标准 ZIP/JAR 容器签名，确认其为跨平台 Java 归档载荷。该类 JAR 在未解包反编译前属不透明二进制，本次 ground_truth 未提供任何 class、Manifest 或字符串证据，因此报告中 LaunchAgents 持久化、屏幕抓取与远控通道等描述均无法在字节层复核。尤为严重的是，原 MD 的 SG 静态命中依据整段为 Windows ShellLink、`.lNk` 混排、ConnectWise RMM 与 `VS9Q8BRRRJ` 签名等另一族样本特征，与本 JAR 毫不相关，属模板串味，必须重写证据段落。建议保留 HSDR 与 3B-Agent 两层研判，剔除 SG，并在补齐解包类名与 Manifest 证据前不得声称深度逆向。

**本地磁盘实测证据锚点**：
- 本地实样 hmar6.jar 确已落盘，字节数 222,543，SHA-256 为 15af5bbf3c8d5e5db41fd7c3d722e8b247b40f2da747d5c334f7fd80b715a649，与报告标题哈希完全一致。
- 文件头 magic 为 `504b030414000808`，即标准 ZIP/JAR 容器签名，可确认其为 Java 归档载荷，而非原生 Mach-O 或 PE 可执行体。
- ground_truth 未包含任何解包后的 class 清单、Manifest 主类或明文字符串，故样本内部行为在静态层面仍不可见。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 第 3 节 SG 命中依据整段描述的是 Windows ShellLink 结构体（SW_SHOWMINNOACTIVE=7）、`.lNk` 后缀混排、conhost/certutil/GZip、8.9MB 膨胀、ConnectWise RMM 静默安装、企业签名 VS9Q8BRRRJ 与盗版激活器 NULL.prova——这些特征在 hmar6.jar 的 ground_truth 中全部不存在，属跨样本模板串味，误导评审。
- 标题与正文声称的 macOS LaunchAgents 持久化、屏幕抓取、文件窃取与远控指令通道，ground_truth 未提供任何解包类名、字符串或配置，纯静态无法复核。
- solvable_layers 标注含 SG，但其静态依据与实际字节零对应，属层级误标。
- parent_event 挂载为 APT28/OSX.Komplex 行动，与 Dark Caracal/CrossRAT 行动族不符，元数据关联存疑。
<!-- CLAUDE_AUDIT_END -->
