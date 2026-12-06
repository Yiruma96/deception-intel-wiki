---
title: "[事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马"
category: "密码框诱导"
hop: "Hop 24A"
active_period: "2024–2025"
region: "拉美、西语区及全球外贸企业"
target_os: "Windows"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 24A"
---

# [事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2024–2025 ｜ **主要波及地区**：拉美、西语区及全球外贸企业 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：Agent Tesla 商业窃密生态

## 一、事件核心摘要

FortiGuard 披露针对西语及外贸企业的 Agent Tesla 钓鱼波次，借仿冒银行 SWIFT 跨境汇款凭证的 Excel 加载项（`transferencia_swift_87647574684.xla`）诱导启用宏，窃取浏览器、邮件客户端与 FTP 凭据及键盘输入。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 假 SWIFT 汇款通知邮件：冒充客户发送“货款已汇出，请查收 SWIFT 水单”邮件附 `.xla` 文件。
- 2. 诱导启用 Excel 宏/漏洞：受害者打开加载项触发混淆下载脚本拉取 .NET 窃密载荷。
- 3. 静默驻留与全量采集：提取 Chrome/Edge/Outlook/FileZilla 凭据、剪贴板与实时击键记录。
- 4. SMTP/Telegram 外传：将打包凭据经被盗 SMTP 服务器或 Telegram Bot 定时回传。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 典型附件名：`transferencia_swift_87647574684.xla`。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截邮件来源 `.xla`/`.xlsm` 触发外连下载及非浏览器进程读取 `Login Data` 凭据库。

## 五、一手权威信源

- [New Agent Tesla Campaign Targeting Spanish-Speaking People - FortiGuard Labs](https://www.fortinet.com/blog/threat-research/new-agent-tesla-campaign-targeting-spanish-speaking-people)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202612_MassLogger_PDFVBE_ExplicitLLMStateMachineComment_138aecbf|Windows 2026-12 MassLogger 221 KB moo890234.pdf.VBE（显式残留 LLM 架构注释 REGISTRY-DRIVEN STATE MACHINE 铁证）]]（`138aecbfa74a` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202611_MassLogger_PO2062060_DoubleLineBoxPadding_JS_b0a3a6f2|Windows 2026-11 MassLogger（首次入库家族）采购单诱饵 PO-2062060 - HOWYOU.JS（双线框线 Unicode 膨胀注释凭据窃密实样）]]（`b0a3a6f22d09` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_AgentTesla_UrgentLPO_ForgedUnity6Header_226KB_JS_c209e8b8|Windows 2026-12 AgentTesla 紧急采购单 DEC URGENT LPO.js（伪造 Unity 6 商业引擎版权头 v6000.0.725 反检测实样）]]（`c209e8b877de` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Web_202405_AgentTesla_HTMLSmuggling_InlinePE_DoubleExt_148bfd4d|Web 2024-05 AgentTesla 内联 Base64 PE 走私 HTML P_O_17777211341..pdf.html（零外联浏览器本地合成 .pdf.exe 实样）]]（`148bfd4d5cf5` · `Web` · 本地实样已落盘）
- [[samples/[sample] WinVBS_GuLoader_2026Dec_ItalianNewOrder_8628f125|[sample] WinVBS_GuLoader_2026Dec_ItalianNewOrder_8628f125（2026-12-05 GuLoader意大利外贸新订单nuovo-ordine-000192884.vbs：与同日土耳其电汇回单同源混淆VBS+curl投放窃密器）]]（`sha256:8628f1255210` · 本地实样已落盘）
- [[samples/[sample] WinBAT_RemcosRAT_2026Dec_MaybankPaymentAdvice_ea691f48|[sample] WinBAT_RemcosRAT_2026Dec_MaybankPaymentAdvice_ea691f48（2026-12-01 马来亚银行汇款通知双扩展名Maybank_PaymentAdviceCopy.pdf.bat：goto跳过伪装System Diagnostics演示注释段执行Remcos载荷）]]（`sha256:ea691f48de38` · 本地实样已落盘）
- [[samples/[sample] WinVBS_GuLoader_2026Dec_TurkishWireReceipt_1eb7e8a3|[sample] WinVBS_GuLoader_2026Dec_TurkishWireReceipt_1eb7e8a3（2026-12-05 GuLoader土耳其语汇款回单Havale dekontu.vbs：混淆VBS+curl离地拉取窃密加载器）]]（`sha256:1eb7e8a3c774` · 本地实样已落盘）
- [[samples/[sample] WinLNK_AgentTesla_2026PO_Certutil_9cd0777a|[sample] WinLNK_AgentTesla_2026PO_Certutil_9cd0777a（2026-11-12 AgentTesla外贸采购单LNK PO-12061723488.lnk：SHELL32图标+最小化cmd与certutil落盘窃密）]]（`sha256:9cd0777a512f` · 本地实样已落盘）
