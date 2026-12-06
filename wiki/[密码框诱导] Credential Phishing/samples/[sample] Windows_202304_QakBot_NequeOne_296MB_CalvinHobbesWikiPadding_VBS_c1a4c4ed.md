---
title: "Windows 2023-04 QakBot 2.96 MB OneNote 陷阱 Neque.one（塞入《卡尔文与霍布斯》漫画维基百科文本稀释内嵌 VBS+PE 实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "QakBot-OneNote-WikiPadding"
sha256: "c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9"
first_seen: "2023-04-24"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c1a4c4ed2d090893\c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.one"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-OneNote-Embedded-ScriptPE", "Windows-Bank-Email-Credential-Theft"]
coercion_mechanisms: ["onenote-embedded-attachment-click-trap"]
evasion_techniques: ["296mb-calvin-and-hobbes-wikipedia-prose-padding", "onenote-hidden-vbscript-and-pe-bundle"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2023-04 QakBot 2.96 MB OneNote 陷阱 Neque.one（塞入《卡尔文与霍布斯》漫画维基百科文本稀释内嵌 VBS+PE 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9` |
| **归档 SHA-256（MalwareBazaar）** | `c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9` |
| **原始文件名 / 类型** | `Neque.one` / `one`（`2,968,940` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `QakBot-OneNote-WikiPadding` |
| **首次捕获日期 / 情报标签** | `2023-04-24` / `1682330454, BB25, one, Qakbot, Quakbot` |
| **本地解包实样路径** | [c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.one](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c1a4c4ed2d090893/c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.one) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c1a4c4ed2d090893\c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.one`) |
| **本地原始加密归档路径** | [c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c1a4c4ed2d090893c08c4fc701008215a17e517e86a912936f9687399d9e6da9.zip`) |
| **挂载父页面** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实样深度逆向摘要

2023-04-24 捕获的极具创意的 2.96 MB **`QakBot` OneNote 文本稀释对抗实样 `Neque.one`**。攻击者为了大幅压低 2.96 MB `.one` 二进制的熵值并干扰自然语言/垃圾邮件分类器，竟然在 OneNote 页面底层成段填充了**经典美国连环漫画《卡尔文与霍布斯》（*Calvin and Hobbes*）的英文维基百科长篇词条**（`a joke about Hobbes taking a bath in the washing machine... Calvinball-style battle`），而暗中同时捆绑了 `<script language="vbscript">` 混淆加载器与完整 PE 二进制！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`one` / `2,968,940` 字节
- 长篇漫画维基文本稀释铁证：在 2,968,940 字节内同时检出大段 `Calvin and Hobbes` 英文维基文章、`<script language="vbscript">` 混淆块及内嵌 `MZ` PE 载荷。

## 4. 真实诱导与攻击链还原

通过劫持邮件线程发送 `Neque.one` -> 凭借大段正常英文维基百科文本绕过文本语义与熵值网关 -> 诱骗在 OneNote 内双击嵌入附件执行 VBS+PE -> 植入 `QakBot` 窃取企业邮箱往来与网银凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 直接扫描 `.one` 容器内嵌入的 `<script language="vbscript">`/`.hta`/PE 载荷（免疫背景维基文本稀释）；`HSDR` 阻断 `ONENOTE.EXE` 派生 `wscript.exe`/`mshta.exe`。
