---
title: "[sample] macOS_CompiledJXA_WavelInstaller_JsOsaDAS_ed980f2f（编译态JXA伪装Wavel应用安装器实样：56KB二进制JsOsaDAS1.00封装macOS脚本逃逸明文文本扫描）"
category: 高危权限诱导
platform: macOS
family: JXA-Wavel-Dropper
sha256: ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec
archive_sha256: 1abe987eac9bd060de83ecd774b121cb51ce9d8c0e2979ad2ddc3d5df7fb9c70
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ed980f2fa0642b1a\\ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec.scpt"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["compiled_apple_script_container", "scpt_document_disguise"]
coercion_mechanisms: ["installer_lure_unverified"]
evasion_techniques: ["compiled_binary_obscures_plaintext_scanning", "non_macho_script_format_evades_binary_rules"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_CompiledJXA_WavelInstaller_JsOsaDAS_ed980f2f（编译态JXA伪装Wavel应用安装器实样：56KB二进制JsOsaDAS1.00封装macOS脚本逃逸明文文本扫描）

> **一句话画像**：采用 macOS 原生 **编译态 JXA（JavaScript for Automation）** 格式封装的假安装器实样（56.4 KB，头部魔数 `JsOsaDAS1.001.00bplist00`）：内嵌 UTF-16 注释明确标榜 **`// "Wavel" // Application installer for macOS`**，利用二进制 `bplist` 封装 + 宽字节编码使传统面向 ASCII 文本与 Mach-O 的双端查杀规则双双失效，由系统合法 `osascript` 运行时直接解释执行窃密/下载逻辑。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/JXA` / `JXA-Wavel-Dropper` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec.scpt` / `Script/Doc` / `56,380` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `packed_or_container_payload` |
| 本地解包实体路径 | [ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec.scpt](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ed980f2fa0642b1a/ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec.scpt) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ed980f2fa0642b1a\ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec.scpt`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec.zip`) |
| 挂载主事件档案 | [[[事件] CVE-2021-30657无Mach-O纯脚本应用捆绑包伪装访达文档图标诱导双击零告警击穿Gatekeeper与公证案]] |

## 2. 实际攻击手法与静态逆向实证

- **`JsOsaDAS` 编译态脚本规避文本静态查杀实证**：由于脚本经 `osacompile` 转为 `JsOsaDAS1.00` + `bplist00` 封装并以 UTF-16 存储源码，普通针对明文 `.scpt`/`.sh`/Mach-O 的静态扫描器难以直接命中其中指令。
- **无 Mach-O 假安装器形态**：代表 macOS 利用原生脚本自动化引擎伪造“软件安装器”的隐蔽分支。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_compiled_jxa_osascript_installer, macos_script_app_gatekeeper_evasion`
  - 诱导/胁迫机制：`fake_wavel_macos_application_installer_lure`
  - 规避与对抗特征：`compiled_binary_jxa_jsosadas_bplist_encoding, utf16_script_body_evades_ascii_rules`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：在静态解析器中内置 `JsOsaDAS` / `FasdUAS`（run-only AppleScript/JXA）识别与 UTF-16 字符串提取管线，对下载来源的编译态脚本安装器直接标危。
  - **HSDR（高敏行为识别）**：监控 `osascript` 加载下载目录编译脚本后发出的外联下载、弹窗索密或持久化写入。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本为编译态 AppleScript/JXA 二进制容器（魔数 JsOsaDAS），ground_truth 未提供任何反编译明文或可读字符串产物，明文静态层无可落地依据，故剔除 SG 静态层。
- **落盘二进制精确校验**：`SHA-256 = ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ed980f2fa0642b1a/ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec.scpt)

**实证复核摘要**：本地实测仅能确认该文件为 56,380 字节的编译态 AppleScript/JXA 容器（魔数 JsOsaDAS），SHA-256 与归档命名自洽且非空落盘。原报告所述 "Wavel" 安装器诱饵、UTF-16 明文注释及 bplist 内嵌窃密/下载逻辑，均未在 ground_truth 中提供反编译或字符串提取产物，无法实证。静态层面因无明文脚本体，仅能做格式与元数据判定，欺骗子类型与家族归属需 osadecompile 或宽字节 strings 提取后方可定性。建议保留该编译态脚本容器赛道，但将证据口径整体回退至格式级实测。

**本地磁盘实测证据锚点**：
- 磁盘实样 ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec.scpt 存在，体积 56,380 字节，actual_sha256 与文件名哈希完全自洽。
- 文件头魔数实测为 4a734f7361444153（ASCII 串 "JsOsaDAS"），表明其为 AppleScript/JXA 编译态脚本容器，而非 Mach-O 可执行文件或归档包。
- 扩展名 .scpt 与编译态脚本容器格式自洽，属于以文档/脚本形态落盘的样本。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 断言内嵌 UTF-16 明文注释含 "Wavel"、bplist 封装结构及窃密/下载逻辑，但 ground_truth 仅给出魔数与体积，未附 osadecompile 或宽字节 strings 提取产物，全部无法校验。
- 原 MD 以 "JXA-Wavel-Dropper" 命名家族并标注触发 osascript 解释执行，属行为推断，缺乏 ground_truth 中的字节级支撑。
- 原 MD 的 solvable_layers 含 SG，与本地实测无可读明文脚本体的静态边界不符，应回退。
<!-- CLAUDE_AUDIT_END -->
