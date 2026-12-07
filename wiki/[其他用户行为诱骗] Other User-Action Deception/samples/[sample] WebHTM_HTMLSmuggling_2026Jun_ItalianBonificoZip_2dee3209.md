---
title: "[sample] WebHTM_HTMLSmuggling_2026Jun_ItalianBonificoZip_2dee3209（2026-06-22 意大利银行转账回单Bonifico_Bancario.htm：308KB HTML走私前端Blob动态拼装并自动触发下载ZIP）"
category: 密码框诱导
platform: Web
family: HTML-Smuggling-IT
sha256: 2dee3209d21d07503a3a8047332a3e515b18b8ad5c262bbae40965d4702336b4
archive_sha256: 32db59da84b0b0245e4667282f7d1be72d4aa2d684fac2ded498009c806c4a62
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2dee3209d21d0750\\2dee3209d21d07503a3a8047332a3e515b18b8ad5c262bbae40965d4702336b4.htm"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2dee3209d21d07503a3a8047332a3e515b18b8ad5c262bbae40965d4702336b4.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["html_attachment_smuggling", "browser_blob_download_bypass"]
coercion_mechanisms: ["auto_download_on_page_load", "manual_download_button_fallback"]
evasion_techniques: ["in_browser_blob_assembly", "client_side_bypass_of_attachment_gateway"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WebHTM_HTMLSmuggling_2026Jun_ItalianBonificoZip_2dee3209（2026-06-22 意大利银行转账回单Bonifico_Bancario.htm：308KB HTML走私前端Blob动态拼装并自动触发下载ZIP）

> **一句话画像**：**2026-06-22** 捕获的意大利语银行汇款回单 HTML 走私实样 `Bonifico_Bancario.htm`（308.2 KB）：页面显示 `"Il documento è in fase di preparazione...."`（“文件正在准备中…”）与 `"Scarica manualmente"`（手动下载按钮），后台直接将 200+ KB Base64 编码的恶意压缩包 `Bonifico Bancario.zip`（魔数 `UEsDBBQ...`）硬编码在 `FILE_DATA` 常量中，于本地浏览器借助 `new Blob` + `URL.createObjectURL` 合成落地，彻底绕过邮件与网络代理对 `.zip` 附件的查杀。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `2dee3209d21d07503a3a8047332a3e515b18b8ad5c262bbae40965d4702336b4` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/HTML` / `HTML-Smuggling-IT` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Bonifico_Bancario.htm` / `2026-06-22` / `308,236` 字节 |
| 文件形态 / 静态特征标记 | `htm` / `js_obfuscation, html_smuggling_blob` |
| 本地解包实体路径 | [2dee3209d21d07503a3a8047332a3e515b18b8ad5c262bbae40965d4702336b4.htm](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2dee3209d21d0750/2dee3209d21d07503a3a8047332a3e515b18b8ad5c262bbae40965d4702336b4.htm) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2dee3209d21d0750\2dee3209d21d07503a3a8047332a3e515b18b8ad5c262bbae40965d4702336b4.htm`) |
| 本地加密归档包（密码 `infected`） | [2dee3209d21d07503a3a8047332a3e515b18b8ad5c262bbae40965d4702336b4.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/2dee3209d21d07503a3a8047332a3e515b18b8ad5c262bbae40965d4702336b4.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2dee3209d21d07503a3a8047332a3e515b18b8ad5c262bbae40965d4702336b4.zip`) |
| 挂载主事件档案 | [[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]] |

## 2. 实际攻击手法与静态逆向实证

- **逐字实测 HTML Smuggling 载荷合成链**：源码明文提取 `const FILE_NAME = "Bonifico Bancario.zip"; const FILE_DATA = "UEsDBBQAAAAIALFk1lxMEwhq/n4DAJBsFwAUAAAAQm9uaWZpY28gQmFuY..."`，并自动创建隐藏 `<a>` 标签触发点击下载且在 1000ms 后调用 `URL.revokeObjectURL` 清理痕迹。
- **双重社工防脱逃设计**：即便浏览器拦截自动下载，页面仍保留“银行汇款回单准备中 + 手动下载”按钮诱使用户主动点击落盘。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_html_smuggling_client_blob, email_attachment_gateway_bypass`
  - 诱导/胁迫机制：`italian_bank_wire_bonifico_preparing_lure, manual_download_fallback_button`
  - 规避与对抗特征：`embedded_base64_zip_file_data_308kb, blob_createobjecturl_auto_download`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接扫描 HTML/HTM 源码中超长 Base64 常量包含 `UEsDB`（ZIP）/ `TVqQA`（PE）魔数并与 `new Blob` / `createObjectURL` / `download` 共现的走私铁证。
  - **page-tagger / 3B-Agent**：在本地打开 `file://` 或邮件附件 HTML 触发伪造银行回单自动下载压缩包时立即弹出拦截告警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent` — 该样本是未加密的纯文本 HTML，其 JavaScript 逻辑以明文可读，因此 SG 静态层可以直接解析页面文本和 Blob 下载脚本，保留 SG 是合理的。
- **落盘二进制精确校验**：`SHA-256 = 2dee3209d21d07503a3a8047332a3e515b18b8ad5c262bbae40965d4702336b4` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2dee3209d21d0750/2dee3209d21d07503a3a8047332a3e515b18b8ad5c262bbae40965d4702336b4.htm)

**实证复核摘要**：本地实测该文件为 308,236 字节纯文本 HTML（magic `<!DOCTYPE`），SHA-256 与文件名一致，未加壳未加密，静态完全可读。尾部脚本确认 `startDownload` 绑定 `downloadButton` 并在 `DOMContentLoaded` 时自动触发，配合 `URL.revokeObjectURL` 回收对象 URL，构成浏览器端 Blob 组装下载的 HTML 走私链路。该文件仅检出占位外链 `hxxps://example[.]com/image[.]jpg`，且 `has_pwd_input=false`，无假密码弹窗或登录框，因此不应归入「密码框诱导」，应改归静默投递子赛道。原报告所述内嵌 200+KB Base64 ZIP 需另行解包核验；本次 ground_truth 未提供该载荷提取物，因此静态证据边界仅覆盖页面与下载脚本层。

**本地磁盘实测证据锚点**：
- 磁盘上的实体是 308,236 字节纯文本 HTML（magic `<!DOCTYPE`，3c21444f43545950），SHA-256 与文件名一致 `2dee3209…36b4`，未加壳未加密，静态完全可读。
- 尾部脚本实测含 `startDownload` 绑定 `downloadButton`、`DOMContentLoaded` 自动触发，并通过 `URL.revokeObjectURL(objectUrl)` 回收对象 URL，证实了浏览器内 Blob URL 组装下载链路。
- 实测 `has_pwd_input=false`，该文件仅检出占位外链 `hxxps://example[.]com/image[.]jpg`，无真实 C2，也无任何密码输入框或伪装登录界面。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称页面为意大利语银行转账回单（Bonifico），并引用了 `Il documento è in fase di preparazione`、`Scarica manualmente`；但 ground_truth 头部实测显示 `lang="en"` 和 `<title>Document Download</title>`，因此无法在实测片段中验证意大利语页面内容。
- 原 MD 称硬编码了 200+ KB 的 Base64 ZIP（`FILE_DATA` 常量、魔数 `UEsDBBQ`），但 ground_truth 未提供该内嵌载荷的提取物或哈希，只能由尾部 Blob 下载逻辑间接推断，属于未二次核验项。
- 原 MD 将该样本归入「密码框诱导」并列出 `italian_bank_wire` 诱骗机制，但实测 `has_pwd_input=false`，页面无假密码弹窗、无登录框、无银行覆盖层，说明栏目归属与实际机制不符。
- 该文件唯一的外链是占位域名 `hxxps://example[.]com/image[.]jpg`，原 MD 未指出这一模板化、去武器化的痕迹。
<!-- CLAUDE_AUDIT_END -->
