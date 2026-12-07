---
type: sample-analysis
title: "Windows 2026-08 ReportLab 自动化生成假工资单 Payroll_statement.pdf.pdf（双扩展名 + 裸 IP 84[.]54[.]33[.]215:8080/Invoice[.]zip 钓鱼投递实样）"
track: 其他用户行为诱骗
platform: Windows
family: "ReportLab-Payroll-PDFPhish"
sha256: f077cc7061c6c9f0c280ec6507a74b00887f1ebe1047d58ddd0160f7de4fc70c
sample_date: "2026-08-24"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f077cc7061c6c9f0/f077cc7061c6c9f0c280ec6507a74b00887f1ebe1047d58ddd0160f7de4fc70c.pdf"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/f077cc7061c6c9f0c280ec6507a74b00887f1ebe1047d58ddd0160f7de4fc70c.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["pdf_link_delivery", "raw_ip_payload_host"]
coercion_mechanisms: ["payroll_statement_urgency_lure"]
evasion_techniques: ["double_extension_pdf", "raw_ip_nonstandard_port_8080"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-08 ReportLab 自动化生成假工资单 Payroll_statement.pdf.pdf（双扩展名 + 裸 IP 84[.]54[.]33[.]215:8080/Invoice[.]zip 钓鱼投递实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`ReportLab-Payroll-PDFPhish` | 关联事件页：[[[事件] 伪造采购PDF内嵌链接跳转高仿Dropbox登录页窃取企业密码]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `f077cc7061c6c9f0c280ec6507a74b00887f1ebe1047d58ddd0160f7de4fc70c` |
| **归档 SHA-256（MalwareBazaar）** | `f077cc7061c6c9f0c280ec6507a74b00887f1ebe1047d58ddd0160f7de4fc70c` |
| **原始样本名 / 格式 / 体积** | `Payroll_statement.pdf.pdf` / `pdf` / `52,222` bytes |
| **捕获时间 / 家族标签** | `2026-08-24` / `ReportLab-Payroll-PDFPhish` |
| **本地解压样本路径（永久留存）** | [f077cc7061c6c9f0c280ec6507a74b00887f1ebe1047d58ddd0160f7de4fc70c.pdf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f077cc7061c6c9f0/f077cc7061c6c9f0c280ec6507a74b00887f1ebe1047d58ddd0160f7de4fc70c.pdf) |
| **本地原始加密归档（永久留存）** | [f077cc7061c6c9f0c280ec6507a74b00887f1ebe1047d58ddd0160f7de4fc70c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f077cc7061c6c9f0c280ec6507a74b00887f1ebe1047d58ddd0160f7de4fc70c.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-08-24 实时捕获的批量 Python 自动化生成薪资钓鱼 PDF 实样 **`Payroll_statement.pdf.pdf`**（52.2 KB，带重复后缀 `.pdf.pdf`）。PDF 元数据暴露其由 Python `ReportLab` 引擎程序化批量生成（`ReportLab Generated PDF document` + `FormXob` 图像卡片），以高点击率的“员工工资对账单”诱骗职场人士点击页面内嵌 `/URI` 按钮，直接跳转裸 IP 非标端口 **`hxxp://84[.]54[.]33[.]215:8080/Invoice[.]zip`** 下载窃密木马或引导进入二阶段凭据收割页。

### 实测字节级取证证据
- ReportLab 自动化生成与裸 IP 下载链接铁证：`ReportLab Generated PDF document` + `/URI (hxxp://84[.]54[.]33[.]215:8080/Invoice[.]zip)`（52,222 字节）。

## 3. 端到端诱骗与执行链条

自动化批量生成 `Payroll_statement.pdf.pdf` 群发至企业邮箱 -> 诱骗员工查看薪资明细点击内嵌按钮 -> 从裸 IP 8080 端口下载 `Invoice.zip` 触发凭据窃密载荷。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, page-tagger, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `ReportLab` 批量生成 PDF 内嵌外网裸 IP 非标端口 `.zip`/`.exe` 链接直接 100% 静态判黑；`page-tagger` 与 `HSDR` 阻断浏览器从 PDF 点击跳转至裸 IP 下载压缩载荷。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：PDF 明文含工资单诱饵话术与裸 IP 下载链接 hxxp://84[.]54[.]33[.]215:8080/Invoice[.]zip，可直接文本定级。
- **落盘二进制精确校验**：`SHA-256 = f077cc7061c6c9f0c280ec6507a74b00887f1ebe1047d58ddd0160f7de4fc70c` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f077cc7061c6c9f0/f077cc7061c6c9f0c280ec6507a74b00887f1ebe1047d58ddd0160f7de4fc70c.pdf)

**实证复核摘要**：样本为 ReportLab 批量生成的假工资单 PDF，通过裸 IP 链接投递 ZIP 载荷，属外链投递器而非 UI 密码框钓鱼；因无实际登录框，改写为静默窃密投递子轨，字节层证据充分。

**本地磁盘实测证据锚点**：
- PDF-1.4 由 ReportLab 生成（trailer 注释 digest），正文链接指向 hxxp://84[.]54[.]33[.]215:8080/Invoice[.]zip，裸 IP 配非标端口 8080
- printable_ratio=0.999 全文可读，ui_pwd_hits 仅 cvv，无任何真实密码框控件

**自查纠偏记录（较旧版报告修正项）**：
- MD 归属密码框诱导，但样本内无登录/密码输入控件，ui_pwd_hits 仅命中 cvv 关键词
- 父事件称跳转高仿 Dropbox 登录页，该页面不在本样本字节内，未获证实
- MD 的 solvable_layers 含 page-tagger，但样本为 PDF 无 DOM 页面结构
<!-- CLAUDE_AUDIT_END -->
