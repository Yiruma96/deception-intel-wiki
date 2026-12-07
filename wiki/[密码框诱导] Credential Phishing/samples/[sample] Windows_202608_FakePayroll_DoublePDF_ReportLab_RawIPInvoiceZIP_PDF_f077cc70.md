---
type: sample-analysis
title: "Windows 2026-08 ReportLab 自动化生成假工资单 Payroll_statement.pdf.pdf（双扩展名 + 裸 IP 84[.]54[.]33[.]215:8080/Invoice[.]zip 钓鱼投递实样）"
track: "密码框诱导"
platform: "Windows"
family: "ReportLab-Payroll-PDFPhish"
sha256: "f077cc7061c6c9f0c280ec6507a74b00887f1ebe1047d58ddd0160f7de4fc70c"
sample_date: "2026-08-24"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f077cc7061c6c9f0/f077cc7061c6c9f0c280ec6507a74b00887f1ebe1047d58ddd0160f7de4fc70c.pdf"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/f077cc7061c6c9f0c280ec6507a74b00887f1ebe1047d58ddd0160f7de4fc70c.zip"
parent_page: "[事件] 伪造采购PDF内嵌链接跳转高仿Dropbox登录页窃取企业密码.md"
attack_surface: ["PDF-Phishing-URI-Redirect", "Automated-PDF-Lure-Generation"]
coercion_mechanisms: ["hr-payroll-statement-salary-urgency-lure"]
evasion_techniques: ["reportlab-programmatic-pdf-factory", "raw-ip-nonstandard-port-8080-payload-link"]
solvable_layers: ["SG", "page-tagger", "HSDR", "3B-Agent"]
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
