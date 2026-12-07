---
title: "[事件] 伪造采购PDF内嵌链接跳转高仿Dropbox登录页窃取企业密码"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-64B"
region: "全球"
date: "2026-02"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-64B"
  - "端侧界面诱骗"
---

# [事件] 伪造采购PDF内嵌链接跳转高仿Dropbox登录页窃取企业密码

## 0. §四.4 界面诱骗一句话自检

> 受害者在通过采购PDF附件跳转的高仿Dropbox文件查看登录框中，被“查看紧急采购文档详情”话术诱导输入企业邮箱及密码，导致凭据被实时回传至攻击者Telegram频道。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64B` ｜ **活跃地区**：全球 ｜ **时间**：`2026-02`
- **核心摘要**：攻击者发送紧急企业采购询价邮件并附PDF，受害者点击PDF内嵌AcroForm链接后跳转至高仿Dropbox登录框，输入的企业账号密码随即回传至攻击者Telegram频道。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者发送简短专业的企业采购请求邮件并附带PDF文档以绕过常规邮件检测 → 2. 受害者打开PDF后按提示点击采用AcroForm隐匿的嵌入链接 → 3. 链接先经合法云存储基础设施中转，再呈现高度仿真的Dropbox文件查看登录界面 → 4. 受害者输入企业账号与密码尝试预览文件，凭据立即被外传至攻击者控制的Telegram频道

## 3. 一手通报与诱骗话术原话

> According to researchers, this link directs the target to a 'Trusted Cloud Storage' platform, which then in turn serves up a fake, but convincing looking Dropbox login page.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

警惕PDF附件中跳转至云盘登录页的外部链接，对非dropbox.com官方主域弹出的账号密码框一律拒绝提交。

## 5. 一手核验信源

1. [New Password-Stealing Phishing Campaign Targets Corporate Dropbox Credentials - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/password-stealing-phishing-pdf/)
2. [Dropbox Phishing: How to Identify Scam Emails - CloudSEK](https://www.cloudsek.com/knowledge-base/dropbox-phishing)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202608_FakePayroll_DoublePDF_ReportLab_RawIPInvoiceZIP_PDF_f077cc70|Windows 2026-08 ReportLab 自动化生成假工资单 Payroll_statement.pdf.pdf（双扩展名 + 裸 IP 84[.]54[.]33[.]215:8080/Invoice[.]zip 钓鱼投递实样）]]（`2026-08-24` | `Windows` | `f077cc7061c6`）
