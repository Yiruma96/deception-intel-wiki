---
title: "[sample] macOS_CompiledJXA_WavelInstaller_JsOsaDAS_ed980f2f（编译态JXA伪装Wavel应用安装器实样：56KB二进制JsOsaDAS1.00封装macOS脚本逃逸明文文本扫描）"
category: 高危权限诱导
platform: macOS/JXA
family: JXA-Wavel-Dropper
sha256: ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec
archive_sha256: 1abe987eac9bd060de83ecd774b121cb51ce9d8c0e2979ad2ddc3d5df7fb9c70
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ed980f2fa0642b1a\ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec.scpt"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\ed980f2fa0642b1a5ba0bca65f5b3baee8a7b3f5d149bf295aa4ac7a70b92cec.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_compiled_jxa_osascript_installer
  - macos_script_app_gatekeeper_evasion
coercion_mechanisms:
  - fake_wavel_macos_application_installer_lure
evasion_techniques:
  - compiled_binary_jxa_jsosadas_bplist_encoding
  - utf16_script_body_evades_ascii_rules
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] CVE-2021-30657无Mach-O纯脚本应用捆绑包伪装访达文档图标诱导双击零告警击穿Gatekeeper与公证案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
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
