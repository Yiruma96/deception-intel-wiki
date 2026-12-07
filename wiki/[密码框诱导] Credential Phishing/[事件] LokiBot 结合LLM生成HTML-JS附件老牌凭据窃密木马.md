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
- [[samples/[sample] Windows_202407_LokiBot_HungarianConfirmation_322MB_SubstringSliceCrypter_CMD_6a3e2eec|Windows 2024-07 LokiBot（首次入库经典窃密家族）匈牙利语确认单 3.22 MB megerosites.cmd（64 字符映射表 + 全文 %_:~i,1% 逐字符切片重构实样）]]（`2024-07-25` | `Windows` | `6a3e2eecb7f7`）
- [[samples/[sample] Windows_202510_LokiBot_ItalianPO_ISO_FakePDFDecoy_DocExe_8e6e963f|Windows 2025-10 LokiBot 意大利采购单光盘镜像 Ordine di acquisto.iso（内嵌 _DOC.EXE 与真假发票混排实样）]]（`8e6e963f6859` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_VenomRAT_202605_PurchaseOrder_1MB_CJK_CodepointXOR_JS_57908558|Windows 2026-05 VenomRAT 采购订单 Purchase_Order.js（1.07MB 中文变更日志注释 + 汉字 Unicode 码点异或解码实样）]]（`579085581348`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_AveMaria_WarzoneRAT_202611_PSSecureLoaderV2_AESGZip_PS1_b8219fa8|Windows 2026-11 AveMaria / WarzoneRAT 工程化加载器 PS Secure Loader v2（B64->AES-CBC->GZip->SHA256 校验实样）]]（`b8219fa87e29`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_PureLogsStealer_202611_CVE201711882_RTF_2ad45ed0|Windows 2026-11 PureLogsStealer 12KB CVE-2017-11882 窃密 RTF 实样（2ad45ed0）]]（`2ad45ed0cef2`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_AZORult_ModificationsList_OneNote_EmbeddedPE_1dfc5e26|Windows AZORult OneNote 陷阱 Modifications_List.one（1.08MB 笔记直嵌原生 Windows PE 窃密载荷实样）]]（`1dfc5e26c8fc`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_XWorm_202611_210KB_HexVarNoise_ScriptBlockCreate_BAT_f1569455|Windows 2026-11 XWorm 210KB 十六进制变量混淆批处理（ScriptBlock::Create 无文件执行 + stub_ran.txt 调试残迹实样）]]（`f1569455e60a`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_RemcosRAT_202612_AccountLedger_559MB_FrakturEmoji_JS_89e34df6|Windows 2026-12 RemcosRAT 财务总账 Account Ledger_Dec2026.JS（5.59MB 塞尔维亚语哥特数学花体+Emoji 注释膨胀实样）]]（`89e34df6d978`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_RemcosRAT_202612_ApprovalJS_4MB_14Script_UnicodeBloat_9773d36a|Windows 2026-12 RemcosRAT 审批附件 approval.js（4.01MB 十四种文字超多语种 Unicode 注释膨胀对抗实样）]]（`9773d36ac595`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_VIPKeylogger_TurkishRFQ_LLMStyle_BuildContext_WSF_202611_72b5b777|Windows 2026-11 土耳其语报价请求 VIPKeylogger WSF（LLM 工程风 buildContext + 联动 SNAKEKMK.ps1 实样）]]（`72b5b777ad4c`，`Windows`，永久落盘验证）
- [[samples/[sample] Web_HTML_May2026_CleanJS_NumericCipher_Smuggling_202605_2c132f6b|Web 2026-05 Berlin_Template_Daily_40.html（195KB 类工程命名数值解码数组 HTML Smuggling 工业化集群代表实样）]]（`2c132f6be7d3`，`Web`，永久落盘验证）
