---
title: "[事件] 滥用Azure Blob与AWS S3及Cloudflare Pages合法云存储托管钓鱼登录页"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-45A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "欧美/全球企业"
date: "2025-10"
tactics: ["Defense Evasion", "Credential Access"]
tags:
  - "Hop-45A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 滥用Azure Blob与AWS S3及Cloudflare Pages合法云存储托管钓鱼登录页

## 1. 事件摘要与核心载体
微软（2025 年 10 月）与 Proofpoint 披露，钓鱼团伙广泛滥用 Azure Blob Storage、AWS S3 与 Cloudflare Pages 等合法云对象存储域名托管高仿登录页与跳转脚本，叠加人机验证过滤沙箱，借助云厂商高信誉 SSL 域名直接绕过企业邮件网关与 URL 黑名单。

## 2. 端侧交互行为链（4 阶段）
1. 在合法公有云对象存储创建公开容器托管高仿 Microsoft 365/SSO 登录页 → 2. 通过多级重定向与人机校验拦截安全爬虫分析 → 3. 诱导企业员工在真实云厂商二级域名下输入账号密码与验证码 → 4. 窃取企业云凭据或滥用共享访问签名（SAS）外泄云端数据。

## 3. 权威披露原话与诱骗信号
> Blob Storage could be misused as attacker-controlled infrastructure for hosting malicious payloads, phishing, or C2 scripts.

## 4. 3B Agent 端侧防御与检测要点
端侧浏览器安全引擎对托管在静态对象存储域名（`*.blob.core.windows.net`/`*.s3.amazonaws.com`）却渲染主流云登录密码框的页面直接触发高危拦截。

## 5. 权威一手信源
- [Microsoft Security Blog: Threat Activity Targeting Azure Blob Storage](https://www.microsoft.com/en-us/security/blog/2025/10/20/inside-the-attack-chain-threat-activity-targeting-azure-blob-storage/)
- [Proofpoint: S3 Redirect & Phishing Infrastructure Analysis](https://www.proofpoint.com/us/blog/threat-insight/10-things-i-hate-about-attribution-romcom-vs-transferloader)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] MacStealer_CloudflarePagesDMG_11110a44]] — 1.07 MB 真实在野 macOS `.dmg` 磁盘映像载体，将二阶段窃密下载端点托管于高信誉合法静态云服务 `*.pages[.]dev`（Cloudflare Pages），规避传统域名黑名单并在挂载运行后触发后续密码框与钥匙串窃取。
