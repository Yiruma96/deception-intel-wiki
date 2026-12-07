---
type: sample-analysis
title: "Web 2026-08 滥用微软官方表单 forms[.]cloud[.]microsoft 的假 DocuSign 电子签 PDF（Austrian Exhibition Experts GmbH 1.60 MB 云托管凭据钓鱼实样）"
track: "密码框诱导"
platform: "Web"
family: "MSForms-DocuSignPDF-Phish"
sha256: "b87caf1be3de637e3e0a11b18d34ffeda7ef46f44e43d77f39c99c60772f9b42"
sample_date: "2026-08-12"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b87caf1be3de637e/b87caf1be3de637e3e0a11b18d34ffeda7ef46f44e43d77f39c99c60772f9b42.pdf"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/b87caf1be3de637e3e0a11b18d34ffeda7ef46f44e43d77f39c99c60772f9b42.zip"
parent_page: "[事件] 滥用SharePoint与DocuSign合法域名托管受限文档绕过网关钓鱼.md"
attack_surface: ["PDF-CloudForm-Credential-Phishing", "Legitimate-SaaS-Domain-Abuse"]
coercion_mechanisms: ["forged-docusign-esignature-exhibition-contract-lure"]
evasion_techniques: ["authentic-microsoft-forms-cloud-domain-trust-bypass", "160mb-highres-docusign-pdf-wrapper"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
---

# Web 2026-08 滥用微软官方表单 forms[.]cloud[.]microsoft 的假 DocuSign 电子签 PDF（Austrian Exhibition Experts GmbH 1.60 MB 云托管凭据钓鱼实样）

> 归属主线：`密码框诱导` | 平台：`Web` | 家族：`MSForms-DocuSignPDF-Phish` | 关联事件页：[[[事件] 滥用SharePoint与DocuSign合法域名托管受限文档绕过网关钓鱼]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `b87caf1be3de637e3e0a11b18d34ffeda7ef46f44e43d77f39c99c60772f9b42` |
| **归档 SHA-256（MalwareBazaar）** | `b87caf1be3de637e3e0a11b18d34ffeda7ef46f44e43d77f39c99c60772f9b42` |
| **原始样本名 / 格式 / 体积** | `Austrian Exhibition Experts GmbH_3971574.pdf` / `pdf` / `1,607,684` bytes |
| **捕获时间 / 家族标签** | `2026-08-12` / `MSForms-DocuSignPDF-Phish` |
| **本地解压样本路径（永久留存）** | [b87caf1be3de637e3e0a11b18d34ffeda7ef46f44e43d77f39c99c60772f9b42.pdf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b87caf1be3de637e/b87caf1be3de637e3e0a11b18d34ffeda7ef46f44e43d77f39c99c60772f9b42.pdf) |
| **本地原始加密归档（永久留存）** | [b87caf1be3de637e3e0a11b18d34ffeda7ef46f44e43d77f39c99c60772f9b42.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b87caf1be3de637e3e0a11b18d34ffeda7ef46f44e43d77f39c99c60772f9b42.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-08-12 实时捕获的 **典型“滥用 100% 合法微软云域名绕过全部 URL 信誉黑名单”凭据钓鱼实样 `Austrian Exhibition Experts GmbH_3971574.pdf`**（1.60 MB）。该 PDF 完整仿冒奥地利会展公司发出的 **`Docusign eSignature`** 合同签署文档，内部超链接不指向任何黑产自建域名，而是直指微软官方域 **`hxxps://forms[.]cloud[.]microsoft/Pages/ShareFormPage[.]aspx?id=23P3WUwj6k...&sharetoken=UObNZoH3...`**！由于 `forms.cloud.microsoft` 属于微软一级受信任 SaaS 域名，传统安全网关与浏览器黑名单几乎 100% 放行，受害者点入后便在“官方微软域名页面”内毫无防备地向攻击者创建的表单提交企业邮箱账号与密码！

### 实测字节级取证证据
- DocuSign 伪造 + 微软官方表单 URL 实证：PDF 提取 `Docusign eSignature` 元数据与 `/URI (hxxps://forms[.]cloud[.]microsoft/Pages/ShareFormPage[.]aspx?id=23P3WUwj6kCRV6Ghh-ZsaFsnZTugduRCqvnrlsPi7s9UMFo5OUtRNjdMUU5XWkI3OUZLQVZYR005SC4u&sharetoken=UObNZoH3XiC5VxTb7duv)`（1,607,684 字节）。

## 3. 端到端诱骗与执行链条

以高仿奥地利会展合同 DocuSign PDF 躲过邮件过滤 -> 受害者点击签署按钮跳转至合法 `forms.cloud.microsoft` 表单 -> 在微软官方域名背书下输入企业邮箱密码 -> 表单自动汇总至攻击者后台。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, page-tagger, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对“伪 DocuSign 合同 PDF 指向第三方公开问卷/Microsoft Forms 链接”触发跨品牌语义矛盾告警；`page-tagger` + `3B-Agent` 在浏览器打开 `forms.cloud.microsoft` 且页面表单要求填写 `Password/Email/Login` 字段时实时阻断（完美解决“合法域名黑名单失效”痛点）！
