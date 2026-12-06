---
title: "[sample] macOS_MB_ProseCommentObfuscated_JXADropper_fe77b6b0（英文散文注释伪装混淆JXA脚本实样：69KB随机十六进制变量+文学句段注释稀释熵值规避静态脚本查杀）"
category: 密码框诱导
platform: macOS/JXA
family: ProseObf-JXA-Dropper
sha256: fe77b6b060137fccf7b6e30e53cb57658c6d65de4d898f8e9360d43f8f8a824f
archive_sha256: dc8461da219513209e5256cde9ec63c2c30057d663602de92e0e3d01337646eb
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fe77b6b060137fcc\fe77b6b060137fccf7b6e30e53cb57658c6d65de4d898f8e9360d43f8f8a824f.js"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\fe77b6b060137fccf7b6e30e53cb57658c6d65de4d898f8e9360d43f8f8a824f.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_obfuscated_jxa_osascript
  - macos_credential_stealer_dropper
coercion_mechanisms:
  - script_stage_silent_credential_loader
evasion_techniques:
  - english_prose_block_comment_entropy_dilution
  - 40hex_randomized_js_identifiers_69kb
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
---

# [sample] macOS_MB_ProseCommentObfuscated_JXADropper_fe77b6b0（英文散文注释伪装混淆JXA脚本实样：69KB随机十六进制变量+文学句段注释稀释熵值规避静态脚本查杀）

> **一句话画像**：本地 MalwareBazaar macOS 恶意库捕获的 **69.2 KB 高对抗混淆 JXA/JS 脚本实样**（`fe77b6b06013`）：在每个混淆语句间刻意穿插正常英文散文块注释（如 `/*going farther away all the time and never find our way back to the big*/`）搭配 40 位随机十六进制变量名（`var d8a417bcd899bd0dd7278f8441d2497d5b2f61a2e`），专门用于拉低信息熵、对抗基于词频/N-gram 的机器学习脚本分类器并规避常规关键词检测。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `fe77b6b060137fccf7b6e30e53cb57658c6d65de4d898f8e9360d43f8f8a824f` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/JXA` / `ProseObf-JXA-Dropper` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `fe77b6b060137fccf7b6e30e53cb57658c6d65de4d898f8e9360d43f8f8a824f.js` / `Script/Doc` / `69,168` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `packed_or_container_payload` |
| 本地解包实体路径 | [fe77b6b060137fccf7b6e30e53cb57658c6d65de4d898f8e9360d43f8f8a824f.js](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fe77b6b060137fcc/fe77b6b060137fccf7b6e30e53cb57658c6d65de4d898f8e9360d43f8f8a824f.js) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fe77b6b060137fcc\fe77b6b060137fccf7b6e30e53cb57658c6d65de4d898f8e9360d43f8f8a824f.js`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [fe77b6b060137fccf7b6e30e53cb57658c6d65de4d898f8e9360d43f8f8a824f.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/fe77b6b060137fccf7b6e30e53cb57658c6d65de4d898f8e9360d43f8f8a824f.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\fe77b6b060137fccf7b6e30e53cb57658c6d65de4d898f8e9360d43f8f8a824f.zip`) |
| 挂载主事件档案 | [[[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串]] |

## 2. 实际攻击手法与静态逆向实证

- **“自然语言散文注释稀释恶意特征”对抗样本实证**：与 Wave 30 SVG 样本用透明零不透明度图形节点稀释特征高度同构，印证黑产已普遍针对统计/机器学习检测器设计面向特征分布的对抗填充技术。
- **去注释归一化即可彻底击穿伪装**：在静态 AST 预处理阶段剥离全部 `/*...*/` 注释后，超高比例 40 位十六进制标识符与解码执行结构立即暴露无遗。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_obfuscated_jxa_osascript, macos_credential_stealer_dropper`
  - 诱导/胁迫机制：`script_stage_silent_credential_loader`
  - 规避与对抗特征：`english_prose_block_comment_entropy_dilution, 40hex_randomized_js_identifiers_69kb`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：在脚本检测前强制执行词法剥离注释与空白归一化，精准捕获高密度长随机十六进制变量名与动态求值混淆器指纹。
  - **HSDR（高敏行为识别）**：实时阻断 `osascript -l JavaScript` / `node` 解释器加载该脚本后发起的系统密码框调用或外部下载。
