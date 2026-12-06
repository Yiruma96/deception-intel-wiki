---
title: "[事件] LokiBot 结合LLM生成HTML-JS附件老牌凭据窃密木马"
category: "密码框诱导"
hop: "Hop 24A"
active_period: "2024–2025"
region: "全球企业邮箱用户"
target_os: "Windows"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 24A"
---

# [事件] LokiBot 结合LLM生成HTML-JS附件老牌凭据窃密木马

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2024–2025 ｜ **主要波及地区**：全球企业邮箱用户 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：LokiBot 长期活跃团伙

## 一、事件核心摘要

Broadcom 2025 年 11 月《AI 安全报告》披露，老牌窃密木马 LokiBot 仍在活跃并开始引入大语言模型（LLM）动态生成多态 HTML/JavaScript 钓鱼附件，以规避静态邮件网关查杀并窃取逾百款客户端凭据。

## 二、4 阶段端侧诱骗与交互行为链

- 1. LLM 生成多态钓鱼附件：利用大语言模型批量生成自然语义与多变代码结构的 HTML/JS 附件随邮件投递。
- 2. 浏览器脱壳与载荷释放：受害者打开附件触发多态 JS 脚本解码释放恶意文档或可执行下载器。
- 3. 窃取 100+ 客户端凭据：LokiBot 落地后扫描浏览器、FTP、SSH、邮件客户端与密码管理器存储。
- 4. HTTP POST 外传变现：将凭据压缩上传至面板用于后续 BEC 或内网横向渗透。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 关键演进（Broadcom 2025-11）：LLM 辅助生成多态 HTML/JS 投递附件。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG/page-tagger: 对邮件附件打开的本地 `file://` HTML 文件中含混淆 `Blob` 组装下载行为进行强拦截。

## 五、一手权威信源

- [Broadcom AI Security Report (November 2025, PDF)](https://sed-cms.broadcom.com/sites/default/files/2025-11/2025_11_AI_Security.pdf)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Web_HTML_May2026_CleanJS_NumericCipher_Smuggling_202605_2c132f6b|Web 2026-05 Berlin_Template_Daily_40.html（195KB 类工程命名数值解码数组 HTML Smuggling 工业化集群代表实样）]]（`2c132f6be7d3`，`Web`，永久落盘验证）
