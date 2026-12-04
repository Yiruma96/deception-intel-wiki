---
title: "[事件] GootLoader 入侵千余WordPress站点法律模板SEO投毒攻击"
category: "ClickFix命令诱导"
hop: "Hop 23B"
active_period: "2024–2026"
region: "欧美及全球企业法务/财务/HR"
target_os: "Windows"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 23B"
---

# [事件] GootLoader 入侵千余WordPress站点法律模板SEO投毒攻击

> **归属类别**：`[ClickFix命令诱导] ClickFix Command Lure` ｜ **活跃周期**：2024–2026 ｜ **主要波及地区**：欧美及全球企业法务/财务/HR ｜ **目标端侧**：Windows ｜ **关联组织/家族**：UNC2565 / GootLoader 团伙

## 一、事件核心摘要

Mandiant 与 FBI IC3 2026 年联合预警指出，GootLoader 入侵逾 1,000 个合法 WordPress 站点植入长尾 SEO 投毒页面，专攻搜索“商业合同范本、集体谈判协议、法律表格”的企业员工，诱导下载伪装成文档的 ZIP 内嵌混淆 JScript。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 千站 SEO 精准投毒：劫持合法 WordPress 站点生成海量法律/商业合同模板论坛问答页并霸占搜索前列。
- 2. 伪造论坛下载链接：仅对来自搜索引擎且符合目标地理位置的真实用户展示“免费下载合同模板”链接。
- 3. 诱导双击混淆 JS 文件：下载的 ZIP 包内不含 PDF/DOCX，而是同名 `.js` 脚本，双击即由 `wscript.exe` 执行。
- 4. PowerShell 持久化与横向渗透：经注册表与计划任务持久化，投放 Cobalt Strike 或勒索软件。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 基础设施规模：1,000+ 被入侵 WordPress 站点；载荷特征：ZIP 内含高度混淆 `.js` 脚本。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 强阻断从浏览器下载目录解包后直接由 `wscript.exe` 执行的 `.js` 文件；page-tagger: 识别伪造论坛下载页。

## 五、一手权威信源

- [Finding Malware: Detecting GootLoader with Google Security Operations - Mandiant](https://security.googlecloudcommunity.com/community-blog-42/finding-malware-detecting-gootloader-with-google-security-operations-3915)
- [FBI IC3 Cybersecurity Advisory 2026 on GootLoader (PDF)](https://www.ic3.gov/CSA/2026/261116.pdf)
