---
title: "[sample] BackTrack 原生 NSAlert 逐字诱导前往 Universal Access 面板开启文本击键记录实测逆向（a4992455）"
type: sample-analysis
category: 高危权限诱导
family: BackTrack
platform: macOS
sha256: a499245509baddea463e0967cc35fb826f0d08116aca3fb288a341d536b07718
package: BackTrack/BackTrack
app_name: "BackTrack"
date_analyzed: 2026-12-06
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["macOS_text_input_monitoring", "local_file_logging", "commercial_keylogger_sale"]
coercion_mechanisms: ["paid_license_purchase_lure"]
evasion_techniques: ["minimal_single_macho", "no_embedded_signature", "no_script_components"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [sample-analysis, BackTrack, macOS, 高危权限诱导, 密码框诱导, NSAlert诱导, UniversalAccess面板, 击键日志记录]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\mac\\\\malware\\\\objective_see\\\\BackTrack.zip"
sample_on_disk: true
track: 其他用户行为诱骗
source_pool: local_objective_see
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# 实测样本逆向剖析：BackTrack（`a4992455`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[BackTrack.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/BackTrack.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\BackTrack.zip`)

> **核心归档结论**：本样本（`BackTrack.zip`，仅 31 KB 压缩包、101 KB 未签名极简 Mach-O）展示了桌面端 **最轻量化的原生 `NSAlert` 辅助功能诱导范式**。它无需庞大跨平台框架或复杂混淆脚本，启动后直接通过原生 AppKit `NSAlert` 弹出明确指引，诱导用户前往系统偏好设置的辅助功能面板勾选放行：**`"Universal Access System Preferences panel before BackTrack can log text, or uncheck"`**，一旦在系统设置中获批辅助控制（对应鸿蒙 PC `ohos.permission.CONTROL_DEVICE`），即可跨全桌面持续捕获用户键入的文本与口令内容。

---

## 一、样本元数据与原生指引证据

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `a499245509baddea463e0967cc35fb826f0d08116aca3fb288a341d536b07718` |
| **家族 / 来源** | BackTrack（Objective-See macOS Malware Collection 实测档案 `M4-02`） |
| **核心可执行体** | `BackTrack/BackTrack`（101,248 字节，**`signature_status = unsigned`**） |
| **UI 载体与原版逐字文案** | 原生 **`NSAlert`**；逐字引导文案：**`"Universal Access System Preferences panel before BackTrack can log text, or uncheck"`** |

---

## 二、攻击手法与对端侧检测的启示

1. **极简原生二进制规避脚本审计**：仅 101 KB 的纯原生 Mach-O 即可通过 `NSAlert` 发起高危辅助控制（Accessibility / Universal Access）诱导，不触发任何 `osascript`、Shell 或 WebView 检测规则。
2. **SG + page-tagger 联合拦截**：一档纯 UTG 即可从 `NSAlert` 原生文本树完整读取「引导前往系统偏好设置辅助功能面板以记录文本（`log text`）」的高敏意图，结合 `unsigned` 未签名状态与目标 `CONTROL_DEVICE` 权限，在跳转设置页前即刻完成低成本拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 101 KB 薄 64 位 Mach-O 中可读到 Objective-C selector 与明文 URL 字符串，可作有限的静态层取证，故保留 SG；但原报告所引用的 NSAlert 逐字文案不在实测字节中，SG 无法支撑其 UI 诱导结论。
- **落盘二进制精确校验**：`SHA-256 = a499245509baddea463e0967cc35fb826f0d08116aca3fb288a341d536b07718` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//mac//malware//objective_see//BackTrack.zip)

**实证复核摘要**：本样本为 101 KB 的极简原生 macOS 文本记录工具（档案记录定位为 Modesitt Software 的 BackTrack 商业键盘记录类程序），本地字节仅证实 `writeToFile:atomically:` 本地落盘调用、Apple 站点与厂商购买页 URL，以及管理员侧的溯源注记。原 MD 所述 NSAlert 逐字引导文案在当前 ground_truth 中不可复现，「诱导开启 Universal Access 记录文本」应视为基于家族画像的推断而非字节已证事实。静态可解边界止于字符串/元数据层，需补充反汇编与 AppKit 资源解析方可定论。

**本地磁盘实测证据锚点**：
- ZIP 仅含 2 个成员：`BackTrack/BackTrack`（101,248 B，`cefaedfe` 即 64 位 thin Mach-O，SHA-256 `1996ddc461861c59034fae84a4db45788d9f3b3e809389d36800d194dab138bd`）与 `readme.txt`（195 B）。
- Mach-O 内可提取字符串仅见 `hxxp://www[.]apple[.]com`、`hxxp://www[.]modesittsoftware[.]com/purchase[.]html` 与 `writeToFile:atomically:`，未见网络回传、脚本或权限提示文案。
- `readme.txt` 含 `hxxps://www[.]macupdate[.]com/app/mac/13705/backtrack` 与 `hxxps://www[.]virustotal[.]com/#/file/1996ddc461861c59034fae84a4db45788d9f3b3e809389d36800d194dab138bd/`；`certs` 为空数组。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 引用的逐字 NSAlert 文案 `Universal Access System Preferences panel before BackTrack can log text, or uncheck` 未出现在 ground_truth 的 beh_hits 中（该字段仅含 `writeToFile:atomically:`），无法字节级复现，弹窗诱导结论缺乏本地实测支撑。
- 原 MD 断言 `signature_status = unsigned`；ground_truth 仅显示 `certs` 为空数组（无嵌入证书），不足以完整等价于 codesign 未签名判定。
- `readme.txt` 实为档案整理者的溯源注记（含 MacUpdate 与 VirusTotal 链接），并非恶意作者投放的文档，原 MD 未对此加以区分。
- 原 MD 将 `page-tagger` 列入可解层，但样本为纯原生 Mach-O、无网页/HTML 页面证据，页面标签层不适用。
<!-- CLAUDE_AUDIT_END -->
