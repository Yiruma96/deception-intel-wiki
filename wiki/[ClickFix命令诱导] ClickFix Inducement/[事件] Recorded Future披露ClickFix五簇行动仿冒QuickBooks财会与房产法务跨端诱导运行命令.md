---
title: "[事件] Recorded Future披露ClickFix五簇行动仿冒QuickBooks财会与房产法务跨端诱导运行命令"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-57-Daily"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: false
region: "欧美财会/房产/律所及酒旅行业"
date: "2026-03"
ui_self_check: "财会、律所或房产从业者在仿冒Intuit QuickBooks或行业协作门户的假验证报错弹窗界面，被按当前操作系统动态定制的图文步骤诱导，在Windows运行框或macOS终端粘贴执行混淆命令。"
tags:
  - "Hop-57-Daily"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Recorded Future披露ClickFix五簇行动仿冒QuickBooks财会与房产法务跨端诱导运行命令

## 0. §四.4 界面诱骗一句话自检
> 财会、律所或房产从业者在仿冒Intuit QuickBooks或行业协作门户的假验证报错弹窗界面，被按当前操作系统动态定制的图文步骤诱导，在Windows运行框或macOS终端粘贴执行混淆命令。

## 1. 事件摘要与核心载体
Recorded Future Insikt Group 2026 年 3 月专题报告识别出 5 个独立运作的 ClickFix 威胁集群：除酒旅外，黑产已精准渗透财会（仿冒 Intuit QuickBooks）、房地产与法律服务行业门户，网页通过前端 OS 检测自动向 Windows 访客下发 `Win+R` 引导、向 macOS 访客下发 Terminal 引导，将离地（LotL）命令诱骗标准化为跨平台高 ROI 入口。

## 2. 端侧交互行为链（4 阶段）
1. 通过行业定向邮件或仿冒域名将财会/律所/房产人员导流至高仿 QuickBooks 等业务验证页 → 2. 前端脚本静默识别访客操作系统（Windows vs macOS）动态切换对应视觉引导模板 → 3. 弹出逼真业务校验或故障修复框诱导用户复制命令打开 `Win+R` 或 macOS Terminal 粘贴回车 → 4. 借系统原生工具在内存加载窃密或远控载荷绕过浏览器下载隔离。

## 3. 权威披露原话与界面诱骗信号
> Insikt Group identified five distinct clusters leveraging the ClickFix social engineering technique... impersonating financial application Intuit QuickBooks... targeting sectors as diverse as accounting, real estate, and legal services.

## 4. 3B Agent 端侧防御与检测要点
企业终端通过 GPO 禁用非运维岗位的 Windows Run 对话框并开启 PowerShell 约束语言模式（CLM），端侧识别垂直行业 SaaS 仿冒页叠加剪贴板写入与快捷键教学图文。

## 5. 权威一手信源
- [Recorded Future Insikt Group: ClickFix Campaigns Targeting Windows and macOS](https://www.recordedfuture.com/research/clickfix-campaigns-targeting-windows-and-macos)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] ClickFix_202604_LatAmPoliceGov_PDF_URI_10424910197_8aae82df|ClickFix 2026-04 拉美警方/政务 PDF 诱饵（关联 oficiospolicia / 巴西州政府域 -> 104[.]249[.]10[.]197 ClickFix 跳板实样）]]（`8aae82dfe337`，`Windows`，永久落盘验证）
- [[samples/[sample] ClickFix_GoogleDocs_2026Feb_CloudflareWorkersTelemetry_52284460|[sample] ClickFix_GoogleDocs_2026Feb_CloudflareWorkersTelemetry_52284460（2026-02-28 仿Google Docs供应商文档ClickFix实样：Cloudflare Workers托管+字符拼接混淆命令+实时回传/api/stats/copy-event受害者遥测）]]（`sha256:5228446007c9` · 本地实样已落盘）
