---
title: "[事件] 仿冒Ivanti Pulse Secure安全接入门户叠加钓鱼表单与木马客户端窃取凭据案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2025-10"
hop: "Hop-77B"
ui_self_check: "远程办公员工在搜索跳转进入的高仿Ivanti安全接入网页门户及叠加登录表单中，被下载客户端前需先验证企业账户的提示诱导，输入远程办公账号口令。"
---

# [事件] 仿冒Ivanti Pulse Secure安全接入门户叠加钓鱼表单与木马客户端窃取凭据案

## 0. §四.4 界面诱骗一句话自检
> 远程办公员工在搜索跳转进入的高仿Ivanti安全接入网页门户及叠加登录表单中，被下载客户端前需先验证企业账户的提示诱导，输入远程办公账号口令。

## 1. 事件摘要与核心载体
攻击者通过搜索排名投毒搭建高仿Ivanti安全接入门户，校验搜索引荐头后仅对真实目标展示客户端下载页与叠加凭据表单，窃取企业远程接入凭据或投递木马客户端。

## 2. 端侧交互行为链（4 阶段）
1. 针对安全接入关键词实施搜索结果投毒并校验访问来源头 → 2. 向搜索访客呈现像素级复刻的Ivanti官方下载页面 → 3. 点击下载时弹出叠加凭据钓鱼表单或投递木马安装包 → 4. 窃取远程办公账号口令与网关地址回传控制服务器

## 3. 权威披露原话与界面诱骗信号
> Upon clicking the link impersonating Ivanti, the user is directed to a threat actor-controlled website designed to impersonate the official Ivanti Pulse Secure download page.

## 4. 3B Agent 端侧防御与检测要点
端侧浏览器识别基于搜索引荐头的动态门户伪装与新建仿冒域名，阻断叠加登录表单窃取虚拟专网凭据。

## 5. 权威一手信源
- [Search, Click, Steal: The Hidden Threat of Spoofed Ivanti VPN Client Sites - Zscaler](https://www.zscaler.com/blogs/security-research/spoofed-ivanti-vpn-client-sites)
