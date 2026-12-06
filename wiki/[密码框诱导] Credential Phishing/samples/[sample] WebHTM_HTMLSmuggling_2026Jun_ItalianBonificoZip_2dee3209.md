---
title: "[sample] WebHTM_HTMLSmuggling_2026Jun_ItalianBonificoZip_2dee3209（2026-06-22 意大利银行转账回单Bonifico_Bancario.htm：308KB HTML走私前端Blob动态拼装并自动触发下载ZIP）"
category: 密码框诱导
platform: Web/HTML
family: HTML-Smuggling-IT
sha256: 2dee3209d21d07503a3a8047332a3e515b18b8ad5c262bbae40965d4702336b4
archive_sha256: 32db59da84b0b0245e4667282f7d1be72d4aa2d684fac2ded498009c806c4a62
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2dee3209d21d0750\2dee3209d21d07503a3a8047332a3e515b18b8ad5c262bbae40965d4702336b4.htm"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2dee3209d21d07503a3a8047332a3e515b18b8ad5c262bbae40965d4702336b4.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - web_html_smuggling_client_blob
  - email_attachment_gateway_bypass
coercion_mechanisms:
  - italian_bank_wire_bonifico_preparing_lure
  - manual_download_fallback_button
evasion_techniques:
  - embedded_base64_zip_file_data_308kb
  - blob_createobjecturl_auto_download
solvable_layers:
  - SG
  - page-tagger
  - 3B-Agent
parent_event: "[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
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
