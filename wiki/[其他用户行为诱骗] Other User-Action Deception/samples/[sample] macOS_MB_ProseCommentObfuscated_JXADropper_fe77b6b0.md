---
title: "[sample] macOS_MB_ProseCommentObfuscated_JXADropper_fe77b6b0（英文散文注释伪装混淆JXA脚本实样：69KB随机十六进制变量+文学句段注释稀释熵值规避静态脚本查杀）"
category: 密码框诱导
platform: Cross-Platform
family: ProseObf-JXA-Dropper
sha256: fe77b6b060137fccf7b6e30e53cb57658c6d65de4d898f8e9360d43f8f8a824f
archive_sha256: dc8461da219513209e5256cde9ec63c2c30057d663602de92e0e3d01337646eb
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\fe77b6b060137fcc\\fe77b6b060137fccf7b6e30e53cb57658c6d65de4d898f8e9360d43f8f8a824f.js"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\fe77b6b060137fccf7b6e30e53cb57658c6d65de4d898f8e9360d43f8f8a824f.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["obfuscated_javascript_script", "prose_comment_entropy_dilution"]
coercion_mechanisms: ["silent_execution_without_verified_lure"]
evasion_techniques: ["english_prose_block_comments", "random_40hex_identifiers", "entropy_dilution_against_scanners"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 明文 JavaScript 未加壳未加密，静态层可直接提取注释、标识符与数组结构等特征，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = fe77b6b060137fccf7b6e30e53cb57658c6d65de4d898f8e9360d43f8f8a824f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fe77b6b060137fcc/fe77b6b060137fccf7b6e30e53cb57658c6d65de4d898f8e9360d43f8f8a824f.js)

**实证复核摘要**：实样为 69,168 字节的明文 JavaScript，取证可见其以英文散文块注释包裹字符数组，并用 40 位随机十六进制变量名索引，属高对抗脚本混淆形态；但全文 URL 扫描为空且无密码输入特征，任何窃密或投放行为均未在字节层得到验证。原报告将其定为 macOS/JXA 凭据窃密投放器，ground_truth 却未见 osascript/JXA 或 macOS 专属 API 字面量，平台归属同样缺乏实证。按零信任口径仅能保留「高混淆脚本」这一静态事实，并将子赛道下调为无 UI 的后台投递脚本，行为语义有待反混淆或动态补证。

**本地磁盘实测证据锚点**：
- 实样为 69,168 字节 .js 文件，magic 字节为 2f2a676f696e6720（即 /*going），证实文件以英文散文块注释开头包裹代码。
- 变量名 d8a417bcd899bd0dd7278f8441d2497d5b2f61a2e 为 40 位随机十六进制，并与数组元素间穿插的散文注释共同构成熵稀释混淆结构。
- ground_truth 的 URL 扫描结果为空数组且 has_pwd_input=false：全文未发现任何网络 IOC，也未发现密码输入框特征。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将样本定性为 macOS/JXA 凭据窃密投放器，但 ground_truth 全文 URL 扫描为空、has_pwd_input=false，且未见 osascript/JXA 或 macOS 专属 API 字面量，平台归属与窃密行为均无字节级证据。
- 原 MD 并列声称 SG 可解与凭据窃取语义，但 ground_truth 仅能证实散文注释包裹的字符数组与 40 位十六进制变量名等静态混淆形态，无法验证投放或窃取逻辑。
<!-- CLAUDE_AUDIT_END -->
