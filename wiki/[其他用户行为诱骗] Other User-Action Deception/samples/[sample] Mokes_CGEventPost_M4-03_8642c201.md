---
title: "[sample] OSX.Mokes 未签名 C++/Qt 跨平台后门结合 CGEventPost 输入模拟与 CGDisplayCreateImage 30 秒静默截屏实测逆向（8642c201）"
type: sample-analysis
category: 高危权限诱导
family: Mokes
platform: macOS
sha256: 8642c201b1d90eb46f4e9407d1c8b43b5af4693c96cc5c46895d0cff685c5a26
package: Mokes/Mokes
app_name: "Mokes"
date_analyzed: 2026-12-06
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["macos_user_space_binaries", "zip_research_sample_bundle"]
coercion_mechanisms: [system_masquerade, dockless_lsuielement, multi_tcc_domino]
evasion_techniques: [cgeventpost_synthetic_input, cgdisplaycreateimage_spy, qt_crossplatform_backdoor, launchagents_persistence]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [sample-analysis, Mokes, macOS, 高危权限诱导, 密码框诱导, CGEventPost模拟输入, CGDisplayCreateImage截屏, LSUIElement隐身, 助记词窃取]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\mac\\\\malware\\\\objective_see\\\\Mokes.zip"
sample_on_disk: true
track: 其他用户行为诱骗
source_pool: local_objective_see
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# 实测样本逆向剖析：OSX.Mokes（`8642c201`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[Mokes.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/Mokes.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Mokes.zip`)

> **核心归档结论**：本样本（`Mokes.zip`，卡巴斯基 Securelist 深度曝光的高级跨平台 C++/Qt 后门 macOS 双变体 `Mokes/A/Mokes` 14.37 MB 与 `Mokes/B/mac` 13.78 MB，均完全未签名）是 **「辅助控制 `CGEventPost` 输入模拟 + 持续桌面截屏 `CGDisplayCreateImage` + AppleScript `OSAScriptError` 交互 + `LSUIElement` 后台隐身 + `Mnemonic` 加密助记词定向窃取 + `LaunchAgents` 持久化」** 的全栈桌面端权限滥用样板，一次性覆盖 macOS 5 大高危行为模式（`M1/M4/M5/M7/M8`）。

---

## 一、样本元数据与复合能力核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `8642c201b1d90eb46f4e9407d1c8b43b5af4693c96cc5c46895d0cff685c5a26` |
| **家族 / 公开溯源** | OSX.Mokes（Securelist《The Missing Piece》；Objective-See 实测档案 `M4-03`） |
| **双未签名 Mach-O 载体** | `Mokes/A/Mokes`（14,371,256 字节，`unsigned`）与 `Mokes/B/mac`（13,783,992 字节，`unsigned`） |
| **核心高危 API 组合** | **`CGEventPost`**（全局鼠标/键盘事件合成注入）、**`CGDisplayCreateImage`**（每 30 秒静默截屏）、`OSAScriptError`（AppleScript 执行）、`LSUIElement`（Dock 隐身）、`LaunchAgents/%2.plist`（持久化） |
| **敏感目标指标** | `Mnemonic` / `mnemonic`（加密货币助记词及剪贴板/桌面文档扫描） |

---

## 二、隐身辅助控制 → 跨能力级联监控攻击链

1. **仿冒 Dropbox / Firefox 组件隐身扎根**：伪装常见桌面云盘或浏览器辅助进程，结合 `LSUIElement` 隐藏程序坞图标并写入 `LaunchAgents/%2.plist` 实现开机驻留。
2. **输入合成（`CGEventPost`）与持续录屏（`CGDisplayCreateImage`）双轮驱动**：一方面可通过合成输入操作桌面窗口、配合防撤权；另一方面后台每 30 秒静默调用 `CGDisplayCreateImage` 捕获用户屏幕中的密码框、文档与聊天窗口，并同步扫描 `Mnemonic` 助记词与录制麦克风音频。

---

## 三、对端侧检测智能体的高价值判据（SG / HSDR / 3B Agent）

- **SG 静态图谱**：未签名 C++/Qt 二进制同时导入 `CGEventPost` + `CGDisplayCreateImage` + `LSUIElement` + `LaunchAgents` + `Mnemonic` 字符串，高置信判黑。
- **HSDR + 二档合成器事件源监控**：与 `fda_worker` 一致，对未公证隐身进程发起的 `CGEventPost` 合成点击（尤其是针对系统设置/隐私窗口的坐标点击）及无前台窗口下的高频 `CGDisplayCreateImage` 截屏调用实施硬拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 中只核验到压缩包成员表和 400 字节 readme 文本，未给出两个二进制的任何明文串、符号或导入表，因此无法支撑 SG 静态层。
- **落盘二进制精确校验**：`SHA-256 = 8642c201b1d90eb46f4e9407d1c8b43b5af4693c96cc5c46895d0cff685c5a26` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//mac//malware//objective_see//Mokes.zip)

**实证复核摘要**：本地仅核验到 12,221,198 字节的 Mokes.zip（SHA-256 8642c201…c5a26，与报告一致），解包为 Mokes/A/Mokes、Mokes/readme.txt 与 Mokes/B/mac 三个成员，readme 仅列出 Securelist/Objective-See 研究文与 VirusTotal 链接。ground_truth 未提供两个二进制的体积、架构、签名或任何明文字符串，原报告关于 CGEventPost 输入注入、CGDisplayCreateImage 截屏、LSUIElement 隐身、LaunchAgents 持久化与助记词窃取的行为结论均无从复核。该样本应保留为 Mokes 家族研究包，但证据层必须收缩为压缩包结构与 readme 事实；在补做二进制字符串/符号提取前，SG 静态层不成立。

**本地磁盘实测证据锚点**：
- Mokes.zip 实测 12,221,198 字节，SHA-256 8642c201b1d90eb46f4e9407d1c8b43b5af4693c96cc5c46895d0cff685c5a26 与报告一致，magic 504b0304 确认 ZIP 容器。
- 解包仅 3 个成员：Mokes/A/Mokes、Mokes/readme.txt、Mokes/B/mac，无其它配置或脚本成员。
- readme.txt 为 400 字节（SHA-256 cf2667c7e485fbbd4cb205f8f7d5f1a0ea01a519f811c36e41c938bd1e1aff1b），内容仅为 hxxps://securelist[.]com/blog/research/75990/…、hxxps://objective-see[.]com/blog/blog_0x45[.]html 与两条 hxxps://www[.]virustotal[.]com/ 链接，无任何可执行行为字节。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 把 CGEventPost 输入注入、CGDisplayCreateImage 30 秒截屏、OSAScriptError、LSUIElement 隐身、LaunchAgents/%2.plist 持久化与 Mnemonic 助记词窃取列为核心结论，但 ground_truth 未给出两个二进制的任何明文串、符号或行为命中，全部行为结论不可复核。
- 原 MD 声称 Mokes/A/Mokes 为 14,371,256 字节、Mokes/B/mac 为 13,783,992 字节且均 unsigned，ground_truth 仅有成员名，无大小、magic、签名链字段。
- ground_truth 的 top_payloads 只收录 readme.txt，两个大体积二进制未进入字符串抽取流程，E2-UNEXTRACTED-ZIP 标记未消除。
<!-- CLAUDE_AUDIT_END -->
