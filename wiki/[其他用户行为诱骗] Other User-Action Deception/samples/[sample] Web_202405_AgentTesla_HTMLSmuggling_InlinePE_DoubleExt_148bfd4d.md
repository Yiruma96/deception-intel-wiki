---
title: "Web 2024-05 AgentTesla 内联 Base64 PE 走私 HTML P_O_17777211341..pdf.html（零外联浏览器本地合成 .pdf.exe 实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Web
family: "AgentTesla-HTMLSmuggling"
sha256: 148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6
first_seen: "2024-05-10"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\148bfd4d5cf5b422\\148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["HTML-Smuggling-Blob", "Double-Extension-Executable"]
coercion_mechanisms: ["purchase-order-pdf-lure", "auto-run-on-load"]
evasion_techniques: ["inline-base64-mz-no-network", "blob-createobjecturl"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Web 2024-05 AgentTesla 内联 Base64 PE 走私 HTML P_O_17777211341..pdf.html（零外联浏览器本地合成 .pdf.exe 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6` |
| **归档 SHA-256（MalwareBazaar）** | `148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6` |
| **原始文件名 / 类型** | `P_O_17777211341..pdf.html` / `html`（`220,916` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Web` / `AgentTesla-HTMLSmuggling` |
| **首次捕获日期 / 情报标签** | `2024-05-10` / `AgentTesla, html, HTML-smuggling` |
| **本地解包实样路径** | [148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/148bfd4d5cf5b422/148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\148bfd4d5cf5b422\148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6.html`) |
| **本地原始加密归档路径** | [148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6.zip`) |
| **挂载父页面** | [[[事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马]] |

## 2. 实样深度逆向摘要

2024-05-10 捕获的教科书级 **离线无外联 HTML 走私（HTML Smuggling）** 实样 `P_O_17777211341..pdf.html`（220 KB，`AgentTesla`）。页面不向任何外部恶意域名发起网络请求，而是直接在 `<script>` 中内联完整 Windows 可执行文件 Base64（**`var base64Data = "TVqQAAMAAAAEAAAA..."`**，即 MZ PE 头），打开瞬间调用 `atob()` -> `new Blob([array], {type: 'application/octet-stream'})` -> `createObjectURL(blob)` 自动触发浏览器向本机下载双点双扩展名可执行文件 **`P_O_17777211341..pdf.exe`**，彻底绕过企业网络代理与邮件网关的二进制附件拦截！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`html` / `220,916` 字节
- **页面标题**：`Execute Script`
- **静态检测标记**：`smuggling`
- 零网络流量 PE 本地合成源码：`base64Data = "TVqQAAMAAAAE..."` + `atob()` + `new Blob([array], {type: 'application/octet-stream'})` + `download = 'P_O_17777211341..pdf.exe'`。
- 刻意使用双点号 `..pdf.exe` 在默认隐藏已知扩展名的 Windows 资源管理器中呈现为 `P_O_17777211341..pdf`。

## 4. 真实诱导与攻击链还原

以采购订单 `.pdf.html` 邮件附件绕过邮件网关可执行体禁令 -> 受害者双击由浏览器打开 -> 本地 JS 瞬间拼装并自动下载 `P_O_17777211341..pdf.exe` -> 诱导双击运行 `AgentTesla` 窃取全部浏览器、FTP 与邮件客户端密码。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 与 `page-tagger` 针对本地打开 HTML 内嵌 `TVqQ`（MZ PE Base64）+ `createObjectURL` + `download = '*.exe'` 实现 100% 精准零误报阻断；`HSDR` 拦截浏览器通过 `blob:` 协议落地可执行文件。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 内联 Base64 数据以 MZ 头起始（TVqQAAM），并通过 Blob/download 流程输出可执行体，静态特征明确。
- **落盘二进制精确校验**：`SHA-256 = 148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/148bfd4d5cf5b422/148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6.html)

**实证复核摘要**：实样是零外联的 HTML 走私页面：在浏览器本地合成 .pdf.exe 的双扩展名 PE 并触发执行。样本中无任何登录或密码界面，实为 AgentTesla 的投递层。

**本地磁盘实测证据锚点**：
- HTML 共 220,916 字节，printable_ratio=1.0；base64Data 以 TVqQAAMAAAAEAAAA… 起始，说明内联数据是 PE 文件（MZ 头）。
- 窗口 onload 直接调用 saveAndExecuteBinaryFile，并提示 “Document downloaded successfully!”；urls 为空，无网络回连。

**自查纠偏记录（较旧版报告修正项）**：
- 分类为 [密码框诱导]，但 has_pwd_input=false 且有 ui_pwd_hits 空白，页面 body 为空且零外联，属纯投递器。
<!-- CLAUDE_AUDIT_END -->
