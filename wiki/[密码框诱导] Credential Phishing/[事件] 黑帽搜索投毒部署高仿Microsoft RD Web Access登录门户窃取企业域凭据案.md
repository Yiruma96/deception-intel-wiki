---
title: "[事件] 黑帽搜索投毒部署高仿Microsoft RD Web Access登录门户窃取企业域凭据案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2026-08"
hop: "Hop-77B"
ui_self_check: "远程办公员工在搜索进入的高仿微软远程桌面网页访问登录界面中，被逼真的企业远程连接入口与认证提示诱导，输入内网域账号与密码。"
---

# [事件] 黑帽搜索投毒部署高仿Microsoft RD Web Access登录门户窃取企业域凭据案

## 0. §四.4 界面诱骗一句话自检
> 远程办公员工在搜索进入的高仿微软远程桌面网页访问登录界面中，被逼真的企业远程连接入口与认证提示诱导，输入内网域账号与密码。

## 1. 事件摘要与核心载体
初始访问团伙利用黑帽搜索优化将高仿微软远程桌面网页访问门户推至搜索前列，对真实访客动态渲染克隆登录框套取企业域用户名密码，并回显假报错掩护凭据外传。

## 2. 端侧交互行为链（4 阶段）
1. 注册仿冒远程桌面门户域名并提升搜索引擎排名 → 2. 对搜索来源访客动态渲染高仿远程桌面网页登录框 → 3. 诱导员工输入企业域用户名与密码并回传服务器 → 4. 前端回显伪造登录错误提示掩盖凭据失窃事实

## 3. 权威披露原话与界面诱骗信号
> In these instances, the lookalike sites acted as logon portals that would exfiltrate any entered logon credentials while showing an error message as decoy afterwards.

## 4. 3B Agent 端侧防御与检测要点
端侧浏览器对远程桌面网页门户实施域名证书核验与视觉克隆识别，拦截向未知外部站点提交企业域凭据。

## 5. 权威一手信源
- [Stolen creds and stinging loaders: An initial access campaign via SEO poisoning - WithSecure](https://www.withsecure.com/en/resources-hub/w-labs/initial-access-via-seo-poisoning/)
