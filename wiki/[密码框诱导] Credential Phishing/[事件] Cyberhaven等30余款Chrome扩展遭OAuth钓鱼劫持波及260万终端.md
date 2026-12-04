---
title: "[事件] Cyberhaven等30余款Chrome扩展遭OAuth钓鱼劫持波及260万终端"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-38A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球/Chrome用户"
date: "2024-12"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-38A"
  - "RealWorldCase"
---

# [事件] Cyberhaven等30余款Chrome扩展遭OAuth钓鱼劫持波及260万终端

## 1. 事件摘要与核心载体
Sekoia 与 Darktrace 2024 年 12 月披露，攻击者向 Chrome 扩展开发者公开邮箱发送钓鱼邮件诱导批准恶意 Google OAuth 应用，绕过 MFA 接管发布权限并篡改 Cyberhaven 等逾 30 款扩展，借浏览器静默自动更新在超 260 万终端窃取 Facebook 商业广告与 ChatGPT 会话令牌。

## 2. 端侧交互行为链（4 阶段）
1. 向扩展开发者发送钓鱼邮件诱导授权恶意 OAuth 应用接管商店发布权 → 2. 上传植入窃密脚本的篡改版本并通过商店审核 → 3. 用户浏览器后台静默自动更新至投毒版本 → 4. 拉取远控配置并窃取企业社媒广告与 AI 平台会话 Cookie 外传。

## 3. 权威披露原话与诱骗信号
> Access came from phishing extension developers into authorising a malicious OAuth app that could publish new versions. The injected code fetched a configuration from a C2 server, then harvested credentials such as ChatGPT and Facebook Business tokens.

## 4. 3B Agent 端侧防御与检测要点
企业浏览器需集中管控扩展版本白名单与权限变更审计；开发者账号应禁用第三方非必要 OAuth 授权并使用硬件密钥保护发布权限。

## 5. 权威一手信源
- [Sekoia: Targeted Supply Chain Attack Against Chrome Browser Extensions](https://www.sekoia.com/blog/targeted-supply-chain-attack-against-chrome-browser-extensions)
