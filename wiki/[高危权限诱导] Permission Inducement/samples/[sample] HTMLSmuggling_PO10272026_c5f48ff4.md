---
title: "[sample] HTMLSmuggling_PO10272026_c5f48ff4（2026-10-27 采购单HTML走私：7秒假杀毒扫描动画自动落盘PDF.cmd）"
category: 高危权限诱导
platform: Web/Windows
family: HTMLSmuggling-InvoiceCmd
sha256: c5f48ff4c63352fbdb364ac2fda6a5743d0a00ea868d4dba4ce239b1bc08d272
first_seen: 2026-10-27
parent_event: "[[[事件] 劫持邮件会话发送HTML走私页展示解压密码诱导运行恶意镜像木马]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c5f48ff4c63352fb\c5f48ff4c63352fbdb364ac2fda6a5743d0a00ea868d4dba4ce239b1bc08d272.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c5f48ff4c63352fbdb364ac2fda6a5743d0a00ea868d4dba4ce239b1bc08d272.zip"
attack_surface: ["browser_html_smuggling", "double_extension_executable_lure"]
coercion_mechanisms: ["fake_offline_preview_unavailable", "artificial_7s_progress_anticipation", "fake_virus_free_scan_badge", "downloads_folder_open_coaching"]
evasion_techniques: ["client_side_base64_blob_assembly", "double_extension_pdf_cmd", "zero_external_network_fetch"]
solvable_layers: ["page-tagger", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 高危权限诱导, HTMLSmuggling-InvoiceCmd]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] HTMLSmuggling_PO10272026_c5f48ff4（2026-10-27 采购单HTML走私：7秒假杀毒扫描动画自动落盘PDF.cmd）

> **一句话核心结论**：2026-10-27 捕获的 1.44 MB 采购单（PO）主题 HTML 走私样本，完全离线无外联请求，借“在线预览不可用”与 7 秒进度延迟伪造 `File scanned and confirmed virus free` 绿标背书，在浏览器内存中将 Base64 拼装为双扩展名可执行脚本 `PO10272026.PDF.cmd` 自动落盘并指导受害者前往下载目录双击。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `c5f48ff4c63352fbdb364ac2fda6a5743d0a00ea868d4dba4ce239b1bc08d272` |
| 威胁家族 / 平台 | **HTMLSmuggling-InvoiceCmd** / Web/Windows |
| 捕获日期（MalwareBazaar） | `2026-10-27` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] 劫持邮件会话发送HTML走私页展示解压密码诱导运行恶意镜像木马]] |
| 原始样本名 / 体积 | `PO10272026.PDF.html` / `1,443,205` 字节 |
| 本地样本实体路径 | [c5f48ff4c63352fbdb364ac2fda6a5743d0a00ea868d4dba4ce239b1bc08d272.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c5f48ff4c63352fb/c5f48ff4c63352fbdb364ac2fda6a5743d0a00ea868d4dba4ce239b1bc08d272.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c5f48ff4c63352fb\c5f48ff4c63352fbdb364ac2fda6a5743d0a00ea868d4dba4ce239b1bc08d272.html`) |
| 本地加密归档包（密码 `infected`） | [c5f48ff4c63352fbdb364ac2fda6a5743d0a00ea868d4dba4ce239b1bc08d272.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c5f48ff4c63352fbdb364ac2fda6a5743d0a00ea868d4dba4ce239b1bc08d272.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c5f48ff4c63352fbdb364ac2fda6a5743d0a00ea868d4dba4ce239b1bc08d272.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **全离线浏览器内存走私**：HTML 体积 1,443,205 字节，无任何外部下载 URL，脚本内嵌入超长 Base64 载荷，通过 `atob()` → `Uint8Array` → `new Blob(..., {type: 'application/octet-stream'})` → `URL.createObjectURL(blob)` 动态创建隐藏 `<a>` 标签，指定落盘名为双扩展名 `PO10272026.PDF.cmd`，规避网关 HTTP 附件下载审计。
- **7 秒拟真心理延迟与假杀毒背书**：页面以专业企业卡片样式先展示 `"Online preview unavailable — Preparing your offline view, please wait"`，经 `setTimeout` 延迟 7 秒后自动触发下载并切换为成功态，刻意标注 `"File scanned and confirmed virus free"` 消解安全警觉，同时给出明确操作指令 `"Go to your Downloads folder to view the file."`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `page-tagger` | 识别“在线预览失败 + 假杀毒无毒宣称 + 诱导去下载目录打开文件”的典型走私页视觉与文案组合 | **直接命中** |
| `HSDR` | 拦截浏览器通过 `blob:` 协议在无网络下载流下直接落盘 `.cmd`/`.bat`/`.lnk`/`.iso` 等可执行扩展名文件 | **直接命中** |
| `3B-Agent` | 识别假冒 PDF 预览却落盘 `.PDF.cmd` 批处理文件的扩展名欺诈并阻断执行 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`browser_html_smuggling`, `double_extension_executable_lure`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_offline_preview_unavailable`, `artificial_7s_progress_anticipation`, `fake_virus_free_scan_badge`, `downloads_folder_open_coaching`
- **对抗规避手法（`evasion_techniques`）**：`client_side_base64_blob_assembly`, `double_extension_pdf_cmd`, `zero_external_network_fetch`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `HSDR`, `3B-Agent`
