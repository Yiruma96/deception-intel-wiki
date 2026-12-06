---
title: "Windows 2026-11 FormBook 马来西亚石化询价单 WSF（LLM 风格整洁模块化 JScript 反启发式检测实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "FormBook-LLM-WSF"
sha256: "768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a"
first_seen: "2026-11-24"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\768848d7997a78e9\768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a.wsf"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\768848d7997a78e90052df2fe035fc0710e968d0edaa5c3709817373ef5b963a.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-WSF-JScript-Downloader", "Windows-Browser-Mail-Credential-Theft"]
coercion_mechanisms: ["malaysian-petrochemical-rfq-b2b-pretext"]
evasion_techniques: ["llm-style-clean-modular-jscript-no-obfuscation", "wsf-xml-cdata-wrapper", "multi-campaign-shared-ps1-c2"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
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
