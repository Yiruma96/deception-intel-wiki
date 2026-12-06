---
title: "Web 2026-10 付款回执诱饵 payment-receipt.pdf（/OpenAction 自动跳转 Vercel 白域凭据钓鱼实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Web"
family: "Vercel-OpenAction-PDFPhish"
sha256: "245f16270bf0dfece1ac13f06e2554d059f82b6bc53b1f19b0d835f409b5d80f"
first_seen: "2026-10-02"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\245f16270bf0dfec\245f16270bf0dfece1ac13f06e2554d059f82b6bc53b1f19b0d835f409b5d80f.pdf"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\245f16270bf0dfece1ac13f06e2554d059f82b6bc53b1f19b0d835f409b5d80f.zip"
parent_page: "[事件] UAT-11764利用失陷企业邮箱发定制PDF内嵌二维码诱导员工手机跨屏扫码输M365密码.md"
attack_surface: ["PDF-OpenAction-URI-Redirect", "Web-Credential-Phishing-PaaS"]
coercion_mechanisms: ["payment-receipt-financial-urgency-lure"]
evasion_techniques: ["vercel-app-trusted-paas-domain-hosting", "pdf-openaction-auto-trigger-uri"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Web 2026-10 付款回执诱饵 payment-receipt.pdf（/OpenAction 自动跳转 Vercel 白域凭据钓鱼实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `245f16270bf0dfece1ac13f06e2554d059f82b6bc53b1f19b0d835f409b5d80f` |
| **归档 SHA-256（MalwareBazaar）** | `245f16270bf0dfece1ac13f06e2554d059f82b6bc53b1f19b0d835f409b5d80f` |
| **原始文件名 / 类型** | `payment-receipt.pdf` / `pdf`（`182,397` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Web` / `Vercel-OpenAction-PDFPhish` |
| **首次捕获日期 / 情报标签** | `2026-10-02` / `action1, fake-receipt, fake-update, pdf, rmm` |
| **本地解包实样路径** | [245f16270bf0dfece1ac13f06e2554d059f82b6bc53b1f19b0d835f409b5d80f.pdf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/245f16270bf0dfec/245f16270bf0dfece1ac13f06e2554d059f82b6bc53b1f19b0d835f409b5d80f.pdf) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\245f16270bf0dfec\245f16270bf0dfece1ac13f06e2554d059f82b6bc53b1f19b0d835f409b5d80f.pdf`) |
| **本地原始加密归档路径** | [245f16270bf0dfece1ac13f06e2554d059f82b6bc53b1f19b0d835f409b5d80f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/245f16270bf0dfece1ac13f06e2554d059f82b6bc53b1f19b0d835f409b5d80f.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\245f16270bf0dfece1ac13f06e2554d059f82b6bc53b1f19b0d835f409b5d80f.zip`) |
| **挂载父页面** | [[[事件] UAT-11764利用失陷企业邮箱发定制PDF内嵌二维码诱导员工手机跨屏扫码输M365密码]] |

## 2. 实样深度逆向摘要

2026-10-02 实时捕获的 182 KB 财务回执钓鱼 PDF `payment-receipt.pdf`。该样本结合 PDF **`/OpenAction` + `/URI`**，在文档打开或点击回执查看区时直接导向合法云前端托管白域 **`hxxps://update-two-tau[.]vercel[.]app/payment-receipt`**，借 `*.vercel.app` 的高域名信誉与免费 HTTPS 证书绕过传统 URL 黑名单与邮件网关信誉过滤，将受害者导入高仿云办公/支付凭据登录页。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`pdf` / `182,397` 字节
- **PDF 动作标签**：`/OpenAction, /URI`
- **提取链接指标（已去活）**：`hxxps://update-two-tau[.]vercel[.]app/payment-receipt`
- 白域 PaaS 寄生 + `/OpenAction` 组合：`acts = ['/OpenAction', '/URI']`，目标直指 `hxxps://update-two-tau[.]vercel[.]app/payment-receipt`。
- 印证 2026 公有云白域滥用趋势：与第 41 波 `Action1RMM`（`vercel[.]app`）和腾讯云 COS/Firebase Storage 并列构成白域寄生实证集群。

## 4. 真实诱导与攻击链还原

以财务“付款回执 `payment-receipt.pdf`”发送至财务或业务邮箱 -> 受害者打开触发 `/OpenAction` 或点击查看按钮 -> 跳转 `vercel[.]app` 托管的凭据收割页套取企业账号密码。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对财务回执类 PDF 含 `/OpenAction` 指向随机三词子域 `*.vercel.app` 提高风险权重；`page-tagger` 与 `3B-Agent` 在落地 Vercel 页面渲染登录密码框时通过“托管域与仿冒品牌背离”零误报拦截。
