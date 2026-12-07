---
title: "[sample] HTMLSmuggling_PO10272026_c5f48ff4（2026-10-27 采购单HTML走私：7秒假杀毒扫描动画自动落盘PDF.cmd）"
category: 高危权限诱导
platform: Web
family: HTMLSmuggling-InvoiceCmd
sha256: c5f48ff4c63352fbdb364ac2fda6a5743d0a00ea868d4dba4ce239b1bc08d272
first_seen: 2026-10-27
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c5f48ff4c63352fb\\c5f48ff4c63352fbdb364ac2fda6a5743d0a00ea868d4dba4ce239b1bc08d272.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c5f48ff4c63352fbdb364ac2fda6a5743d0a00ea868d4dba4ce239b1bc08d272.zip"
attack_surface: ["browser_html_smuggling", "client_side_blob_download"]
coercion_mechanisms: ["fake_download_progress_lure", "artificial_delay_before_delivery"]
evasion_techniques: ["blob_object_url_assembly", "zero_external_network_fetch", "delayed_auto_click"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 高危权限诱导, HTMLSmuggling-InvoiceCmd]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, page-tagger, 3B-Agent` — 样本本体是明文 HTML/JS，页面结构与脚本逻辑可静态解析；但 ground_truth 只给出头部与尾部片段以及 1,443,205 字节的总体积，并未解码内嵌载荷或落盘最终的 .cmd 二进制，因此无法对真正执行体做静态字节判定，故不纳入 SG 层。
- **落盘二进制精确校验**：`SHA-256 = c5f48ff4c63352fbdb364ac2fda6a5743d0a00ea868d4dba4ce239b1bc08d272` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c5f48ff4c63352fb/c5f48ff4c63352fbdb364ac2fda6a5743d0a00ea868d4dba4ce239b1bc08d272.html)

**实证复核摘要**：该样本是约 1.44 MB 的明文 HTML 页面，标题为 “Preparing your file”，脚本在浏览器端构造 Blob 对象并经 a.click() 自动下载，7 秒后切换至成功状态，urls 为空表明全程无外联，符合 HTML 走私与下载诱骗的形态。但 ground_truth 仅提供首尾片段，MD 所称的“病毒扫描绿标”与 “PO10272026.PDF.cmd” 双扩展名文件名均无对应字节佐证，最终载荷未落盘，其真实性质不可静态确认。综合分析深度止于页面 JS 行为边界，原报告需据实测证据重写并修正平台与轨道字段。

**本地磁盘实测证据锚点**：
- 磁盘文件实际 SHA-256 为 c5f48ff4c63352fbdb364ac2fda6a5743d0a00ea868d4dba4ce239b1bc08d272，体积 1,443,205 字节，magic 为 3c21444f43545950，对应 `<!DOCTYPE`，确认为明文 HTML 页面。
- text_tail 显示脚本通过 `a[.]click()` 触发下载、以 `URL[.]revokeObjectURL(url)` 释放 Blob 对象，并在 `setTimeout(..., 7000)` 后由 `state-pending` 切换至 `state-done`，构成客户端自包含的延迟自动落盘逻辑。
- ground_truth 中 urls 为空数组且 has_pwd_input 为 false，页面无任何外部网络请求，也无密码输入框，因此不属于密码框诱导或凭据钓鱼。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题与正文声称页面展示 “File scanned and confirmed virus free” 绿色杀毒背书，但 ground_truth 的 text_head/text_tail 中并无该字符串，无法完成字节级验证。
- MD 声称 Base64 拼装并落盘为双扩展名 “PO10272026.PDF.cmd”，ground_truth 仅证实存在 Blob 对象与 revokeObjectURL 调用，未提供该文件名字符串或 Base64 片段证据。
- MD 将 platform 写作非标准枚举值 “Web/Windows”，触发自动化初筛 E8-PLATFORM-NONSTANDARD；同时 source-pool 与 parent 字段在解析层面缺失，与 frontmatter 中已写的 parent_event 不一致。
- 该样本被归入 [高危权限诱导] 轨道，但实测字节中无 UAC 提权、无障碍授权或权限弹窗诱导，实际形态为 HTML 走私下载诱骗，轨道归属需重新界定。
<!-- CLAUDE_AUDIT_END -->
