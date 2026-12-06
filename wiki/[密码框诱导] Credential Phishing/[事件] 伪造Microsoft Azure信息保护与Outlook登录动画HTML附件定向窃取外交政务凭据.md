---
title: "[事件] 伪造Microsoft Azure信息保护与Outlook登录动画HTML附件定向窃取外交政务凭据"
category: 密码框诱导
tags: [密码框诱导, HTML附件钓鱼, AzureAIP, Outlook仿冒, Formcarry, 外交鱼叉]
created: 2026-12-06
updated: 2026-12-06
---

# [事件] 伪造Microsoft Azure信息保护与Outlook登录动画HTML附件定向窃取外交政务凭据

## 1. 事件与攻击范式概述
攻击者向欧洲外交及政府机构人员投递高仿真 HTML 钓鱼附件（文件名伪装为俄乌和谈或欧盟薪资新规等敏感主题），浏览器打开后先播放 3 秒高仿 Outlook Web 登录过渡动画（`Signing in...` → `Verifying credentials...` → `Opening mailbox...`），随即在模糊化处理的 2.6 MB 内嵌 PDF 文档底图上弹出仿冒 **Microsoft Azure Information Protection (AIP)** 文档受保护凭据验证弹窗。

## 2. 核心诱骗与规避机制
- **目标账号预填充与社会工程降防**：HTML 内直接预填受害者真实政务邮箱至可见与隐藏表单域，仅要求输入密码并校验最小长度，制造“已识别本机企业会话、仅需二次核验”的真实感。
- **SaaS 合法表单中转回传**：凭据不发往自建恶意域名，而是通过 `XMLHttpRequest` 提交至合法无服务器表单平台 `formcarry[.]com`，规避传统网络层域名信誉拦截。
- **回传成功即时去模糊反馈**：收到上游确认响应后立即撤销背景 PDF 的 CSS 模糊滤镜并恢复页面滚动，使受害者误以为验证已正常通过，大幅延迟凭据泄露感知。

## 3. 端侧检测切入点
- **page-tagger 页面打标**：本地 `file://` 或邮件客户端临时目录打开的 HTML 页面同时包含高仿微软品牌/Azure AIP 视觉模板、密码输入框与外部 SaaS 表单 POST 目标，属于极高置信度凭据诱骗页面。
- **3B-Agent 语义研判**：核验“离线 HTML 附件要求输入企业邮箱密码解密 PDF”这一架构矛盾（真实 AIP 加密文档不会经由离线 HTML 表单向第三方表单服务提交明文口令）。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Web_PDF_PurchaseOrder_CompromisedBR_OutlookO365_Phish_2b2185b4|Web 采购订单 PO.pdf 凭据钓鱼（滥用被黑巴西网站路径伪装 mail.outlookoffice365.com.html 实样）]]（`2b2185b4b4e1`，`Web`，永久落盘验证）
- [[samples/[sample] Web_HTML_SpanishOrderSpec_334KB_HexObf_Smuggling_d9fab11c|Web 西班牙语外贸订单规范 334KB 重度混淆 HTML Smuggling 实样（desckvbrat[.]com[.]br / d9fab11c）]]（`d9fab11ca456`，`Web`，永久落盘验证）
- [[[sample] WebPhish_AzureAIP_Outlook_0e1d84f7]] — 2.62 MB 定向外交 HTML 附件，预填匈牙利外交部官员邮箱，先播放 3 秒 Outlook 登录过渡动画再以模糊 PDF 文档诱骗在假 Azure AIP 密码框输入口令，借合法表单平台 `formcarry[.]com` 外传并在收到确认后取消模糊以掩盖窃密。
