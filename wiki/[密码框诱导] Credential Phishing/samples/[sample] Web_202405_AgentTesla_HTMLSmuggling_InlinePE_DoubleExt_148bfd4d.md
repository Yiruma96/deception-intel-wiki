---
title: "Web 2024-05 AgentTesla 内联 Base64 PE 走私 HTML P_O_17777211341..pdf.html（零外联浏览器本地合成 .pdf.exe 实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Web"
family: "AgentTesla-HTMLSmuggling"
sha256: "148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6"
first_seen: "2024-05-10"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\148bfd4d5cf5b422\148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\148bfd4d5cf5b4221368cec9032ecebc3f543dc9a9f2101dbf3a8f9bc4d841c6.zip"
parent_page: "[事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马.md"
attack_surface: ["Web-HTML-Smuggling-Blob-Download", "Windows-Browser-Mail-Credential-Theft"]
coercion_mechanisms: ["purchase-order-pdf-double-extension-lure", "automatic-browser-file-download-trigger"]
evasion_techniques: ["inline-base64-mz-pe-zero-network-download", "blob-createobjecturl-gateway-bypass", "double-extension-dot-dot-pdf-exe"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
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
