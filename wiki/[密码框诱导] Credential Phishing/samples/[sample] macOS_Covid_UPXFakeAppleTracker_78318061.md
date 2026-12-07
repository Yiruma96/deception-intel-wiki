---
title: "[sample] macOS_Covid_UPXFakeAppleTracker_78318061（SentinelOne披露OSX.Covid 704KB UPX加壳样本：借疫情热点冒充苹果官方组件投毒macOS）"
category: 高危权限诱导
platform: macOS
family: OSX.Covid
sha256: 7831806172857a563d7b4789acddc98fc11763aaf3cedf937630b4a9dce31419
archive_sha256: 809631d5c1dfd10a9e185e7ca312eeddcdb46b3ba4afa60ab8cb61accbf3a5fa
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\7831806172857a56\\covid"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Covid.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["upx_packed_macho", "unknown_payload_capability"]
coercion_mechanisms: ["unverified_pandemic_theme_lure"]
evasion_techniques: ["upx_packing", "unsigned_binary"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假系统密码框（ArkUI Dialog + TextInput 密码输入 + 系统口吻标题/图标伪装），叠加黑5 侧载包名冒充系统组件与 LSUIElement 式后台隐身（pt_dossier has_lsuielement=true / has_system_masquerade=true）"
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本经 UPX 加壳，除壳标记外无任何明文行为字符串或 IOC，静态图谱无可提取特征，故剔除 SG，仅保留行为侧 HSDR 与 3B-Agent。
- **落盘二进制精确校验**：`SHA-256 = 7831806172857a563d7b4789acddc98fc11763aaf3cedf937630b4a9dce31419` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7831806172857a56/covid)

**实证复核摘要**：实样确为 704 KB 级未签名 x86_64 Mach-O，字节证据仅能证明其经 UPX 加壳，壳内载荷未在本地解压，真实能力与投递叙事均处于静态不可见状态。原报告将疫情热点诱饵、冒充苹果组件等情节作为已证事实，并给出与 Windows ShellLink 相关的 SG 命中依据，均超出 ground_truth 可验证范围。应改写为不透明二进制口径，诚实声明静态分析止步于壳层。

**本地磁盘实测证据锚点**：
- 本地样本为 704,528 字节 Mach-O x86_64（magic cffaedfe），SHA-256 与 MD 一致，bin_certs 为空（未签名）
- 唯一可提取明细字符串为 UPX 壳标记 "$Info: This file is packed with the UPX executable packer hxxp://upx[.]sf[.]net $"
- 除该壳标记外，ground_truth 未提供任何 URL、域名或行为字符串

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的 SG 命中依据再次写成解析 Windows ShellLink（SW_SHOWMINNOACTIVE=7 加文档/记事本），与 UPX 加壳 macOS Mach-O 完全不符
- 原 MD 宣称 SG+HSDR 可命中，但样本加壳后无明文行为字符串，静态边界必须降级为不透明二进制口径
- 原 MD 所述冒充苹果官方疫情健康更新的诱导叙事，在 ground_truth 中仅能对应文件名 covid，无可验证界面文案、外联 URL 或行为字节
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码框（ArkUI Dialog + TextInput 密码输入 + 系统口吻标题/图标伪装），叠加黑5 侧载包名冒充系统组件与 LSUIElement 式后台隐身（pt_dossier has_lsuielement=true / has_system_masquerade=true）
- **界面诱骗规格（UI 复现要素）**：窗口载体：[同族参考] 经 osascript display dialog 调起系统级模态弹窗（pt_dossier 检测信号 PWD_DIALOG，sanitized_dialogs 为空、无实测文案）。标题/图标伪装：[同族参考] 冒充 Apple 官方组件（has_system_masquerade=true），建议 ArkUI 侧使用苹果风格圆角卡片 + 系统图标。逐字文案：[同族参考，非字节实测] 以『输入密码以继续 / 验证您的身份』类系统口吻索要管理员密码，主按钮「好」、次按钮「取消」。注意：UPX 壳导致弹窗原文无法从本地字节读出，务必按同族参考还原并在演示中标注为推演。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以 Covid.zip 归档分发（pt_dossier archive_name_match 命中同名归档；[实测] 解包后为 704,528 字节 x86_64 Mach-O），借 COVID 疫情热点诱使目标解压并双击运行，属未签名归档侧载投递（[同族参考] 疫情主题诱饵）。
- Step 2 (身份伪装/绕过): 二进制仅 5 条 load command、符号表 sym_count=0、runtimes=UPX_PACKED，整体被 UPX 壳压缩以隐藏导入表与字符串；code_sig.signed=false、adhoc=false、entitlements 为空，完全未签名，Gatekeeper 需用户右键『仍要打开』（[同族参考] 结合冒充 Apple 的 masquerade 信号）。
- Step 3 (诱骗界面与交互): 运行后弹出系统级假密码框索要管理员密码（[同族参考：pt_dossier PWD_DIALOG 信号 + 行为1A 标注]），弹窗标题/图标伪装成 Apple 官方组件，按钮为确认/取消，诱导用户键入系统密码；静态因 UPX 压缩无法读出原文。
- Step 4 (关键系统API/命令调用): [同族参考] 密码采集经由 osascript 的 display dialog（原生 NSAlert 类）实现，并与系统设置跳转、辅助功能级联自授权组合使用（pt_dossier mapped_behaviors 含行为4·设备控制级联/防撤权）；本样本 api_symbols/objc_methods 均为空，具体符号无法静态确认。
- Step 5 (窃密/持久化/外传): [同族参考] 窃得凭据加密打包后经 C2 回传并建立持久化（LaunchAgent 类），同时以 LSUIElement 式无 Dock 图标方式隐身（has_lsuielement=true）；[实测] 本地静态仅可见壳自身 URL hxxp://upx[.]sf[.]net，真实 C2 因加壳不可见。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O 为 x86_64、ncmds=5、sym_count=0、runtimes 标记 UPX_PACKED，证实二进制整体被 UPX 壳压缩、导入表不可见
- code_sig.signed=false、adhoc=false、entitlements=[]，样本无任何代码签名与授权声明
- api_symbols/objc_classes/high_value_strings 均为空数组，唯一静态可见 URL 为 hxxp://upx[.]sf[.]net（UPX 壳自身痕迹，非恶意 C2）
- pt_dossier 以 archive_name_match 命中 Covid.zip 档案（catalog OS-025），mapped_behaviors 标注行为1A假密码框/行为4级联/行为5隐身，并带 MASQ_HIDDEN、PWD_DIALOG 信号

> **静态 vs 动态边界诚实声明**：本地字节仅能证实 UPX 加壳、完全未签名与壳 URL 三件事；假密码弹窗的具体文案、osascript 调用及持久化命令均因 UPX 压缩无法静态读出，已全部以 pt_dossier（archive_name_match）与 SentinelOne 披露的同族动态行为标注 [同族参考]，未冒充静态直出。
<!-- HARMONYOS_REPRO_END -->
