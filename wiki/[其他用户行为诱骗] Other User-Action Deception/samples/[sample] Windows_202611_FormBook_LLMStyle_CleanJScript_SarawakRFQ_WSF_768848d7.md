---
title: "Windows 2026-11 FormBook 马来西亚石化询价单 WSF（LLM 风格整洁模块化 JScript 反启发式检测实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "FormBook-LLM-WSF"
sha256: 768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a
first_seen: "2026-11-24"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\768848d7997a78e9\\768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a.wsf"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-WSF-JScript-Downloader", "Script-Based-Payload-Staging"]
coercion_mechanisms: ["b2b-rfq-order-lure-unverified"]
evasion_techniques: ["llm-style-clean-modular-jscript", "wsf-xml-cdata-wrapper", "no-obfuscation-low-entropy"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-11 FormBook 马来西亚石化询价单 WSF（LLM 风格整洁模块化 JScript 反启发式检测实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a` |
| **归档 SHA-256（MalwareBazaar）** | `768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a` |
| **原始文件名 / 类型** | `RFQ - SPSB-MA2-AR-2026-028  _ SUPPLY AND DELIVERY OF SPARE PARTS AND ACCESSORIES TO SARAWAK PETCHEM.wsf` / `wsf`（`3,836` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `FormBook-LLM-WSF` |
| **首次捕获日期 / 情报标签** | `2026-11-24` / `Formbook, wsf` |
| **本地解包实样路径** | [768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a.wsf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/768848d7997a78e9/768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a.wsf) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\768848d7997a78e9\768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a.wsf`) |
| **本地原始加密归档路径** | [768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a.zip`) |
| **挂载父页面** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实样深度逆向摘要

2026-11-24 实时捕获的针对马来西亚沙捞越石化企业的 B2B 询价单诱饵 **`RFQ - SPSB-MA2-AR-2026-028 _ SUPPLY AND DELIVERY OF SPARE PARTS AND ACCESSORIES TO SARAWAK PETCHEM.wsf`**（3,836 字节，`FormBook`；同日另见针对土耳其企业的 `TEKLİF TALEP` 变种 `c3a4cac3` 指向同一后端）。该样本是 2026 年 **AI/LLM 辅助编写“零混淆整洁工程代码”反启发式对抗** 的典型实证：全文件无任何高熵乱码，反而带有规范的 `// ---- Execution context builder ----`、`// ---- Stage 1: ensure working directory exists ----` 分节注释与 `buildContext`/`ensureDirectory`/`ScriptAPI` 面向对象接口，却暗中从 `hxxps://whispragency[.]com/cnokulg/nlcayps/knarics/36KMK[.]ps1` 拉取并执行 `FormBook` 凭据窃密体。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`wsf` / `3,836` 字节
- **关键脚本/指令命中**：`powershell, wscript.shell, activexobject, xmlhttp, <job, <script`
- **提取网络指标（已去活）**：`hxxps://whispragency[.]com/cnokulg/nlcayps/knarics/36KMK[.]ps1`
- LLM 整洁工程风反高熵检测：规范 `'use strict'` + 分段注释 + `ScriptAPI` 链式封装，传统以“混淆度/熵值/eval 密度”为指标的脚本检测模型极易误判为正常自动化运维脚本。
- 跨国精准商贸投毒同源铁证：与同日土耳其语 `TEKLİF TALEP NO50023_docx.wsf`（`c3a4cac3`）共享完全一致的代码结构与 `whispragency[.]com/cnokulg/nlcayps/knarics/` 投递目录。

## 4. 真实诱导与攻击链还原

以高逼真工业备件询价单邮件诱骗采购员双击 `.wsf` -> `wscript.exe` 解析 `<script language="JScript">` -> 通过 `ensureDirectory` 创建 `C:\Temp\` 并拉取运行 `36KMK.ps1` -> 注入内存执行 FormBook 窃取浏览器与企业邮箱密码。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 强调绝不能仅依赖熵值/混淆特征，应对 `.wsf` 内 `ActiveXObject('Scripting.FileSystemObject')` + `XMLHTTP` 拉取远程 `.ps1` 执行的语义图谱静态判黑；`HSDR` 阻断 `wscript.exe` 派生 `powershell.exe` 链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 明文 WSF/JScript 且完全无混淆，URL、COM 对象与状态机结构可直接静态还原，SG 层完全适用。
- **落盘二进制精确校验**：`SHA-256 = 768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/768848d7997a78e9/768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a.wsf)

**实证复核摘要**：该 WSF 是一份无混淆、LLM 风格整洁模块化的 JScript 下载器，通过 MSXML2.XMLHTTP 从 `hxxps://whispragency[.]com/.../36KMK[.]ps1` 拉取载荷，并借助 FileSystemObject/WScript.Shell 落地至工作目录，属于低特征静态文本投放。本地字节中不存在假密码弹窗、网页登录框或覆盖层，`has_pwd_input` 为 false，故应归为静默窃密投递脚本子轨。原报告所称的跨活动共享 C2 与浏览器/邮箱凭据窃取，均超出该单样本可证边界。

**本地磁盘实测证据锚点**：
- 落盘 3,836 字节，SHA-256 与 `768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a` 一致，magic 为 `3c3f786d6c207665`，确为 WSF JScript CDATA 脚本。
- 硬编码 `hxxps://whispragency[.]com/cnokulg/nlcayps/knarics/36KMK[.]ps1`，并通过 `ActiveXObject('MSXML2[.]XMLHTTP')` 下载、`Scripting[.]FileSystemObject` 与 `WScript[.]Shell` 落地执行。
- `has_pwd_input` 为 false，代码由 `buildContext`/`initialContext`/`currentState` 等模块化函数组成，无任何密码输入或 UI 组件。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的 `multi-campaign-shared-ps1-c2` 断言无法由单样本 ground_truth 验证，本地仅见唯一 URL `36KMK[.]ps1`，跨活动共享 C2 需额外样本比对。
- 原 MD 的 `Windows-Browser-Mail-Credential-Theft` 在本地字节中无实现证据，脚本仅完成 HTTP 下载与落盘执行。
- 原 MD 声称的马来西亚砂拉越石化询价单原始文件名与诱饵文案不在 ground_truth 的 `file_name`/文本片段中，无法核验；且 `密码框诱导` 归属与实际无 UI 不符。
<!-- CLAUDE_AUDIT_END -->
