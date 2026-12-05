---
title: "[事件] DuckTail与NodeStealer在职场社媒私信发伪装PDF图标的营销方案压缩包盗广告账户"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-56B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球数字营销与跨境电商团队"
date: "2023-08"
ui_self_check: "市场营销人员在LinkedIn或Messenger私信解压高薪招聘/品牌合作压缩包窗口，被多张真实宣传图掩护下伪装成PDF图标的`.lnk`/`.exe`诱导双击打开，前台展示真招聘PDF同时窃走商务广告会话。"
tags:
  - "Hop-56B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] DuckTail与NodeStealer在职场社媒私信发伪装PDF图标的营销方案压缩包盗广告账户

## 0. §四.4 界面诱骗一句话自检
> 市场营销人员在LinkedIn或Messenger私信解压高薪招聘/品牌合作压缩包窗口，被多张真实宣传图掩护下伪装成PDF图标的`.lnk`/`.exe`诱导双击打开，前台展示真招聘PDF同时窃走商务广告会话。

## 1. 事件摘要与核心载体
Unit 42 与 eSentire 披露 DuckTail 及 NodeStealer 围猎企业数字营销人员的社工链：在 LinkedIn 与 Facebook 私信洽谈高薪广告投手岗位或品牌推广，发送 `JOB DETAILS.rar` 压缩包，内含正常 PNG 海报与伪装成 PDF 图标的 `.lnk`/可执行文件；双击后前台正常打开岗位说明 PDF 消除戒心，后台窃取浏览器 Cookie 接管企业 Meta Business 广告账户。

## 2. 端侧交互行为链（4 阶段）
1. 在职场与社交平台私信企业广告投手洽谈高薪职位或品牌合作项目 → 2. 发送云盘托管的品牌策划压缩包绕过企业邮件安全网关 → 3. 解压窗口展示正常图片与伪装成 PDF 文档图标的恶意 `.lnk`/可执行文件诱导双击 → 4. 前台弹出真实岗位 PDF 掩护，后台调接口窃取商务广告管理权限。

## 3. 权威披露原话与界面诱骗信号
> the user was sent a .rar file PASSION FACEBOOK ADS SPECIALIST - JOB DETAILS.rar which contained a handful of PNG images and a .lnk (shortcut) file masquerading as a PDF.

## 4. 3B Agent 端侧防御与检测要点
资源管理器强制暴露 `.lnk`/`.exe` 真实扩展名，端侧拦截社交软件接收的压缩包内携带 PDF 图标却拉起脚本/窃取浏览器 Cookie 数据库的伪装文件。

## 5. 权威一手信源
- [Unit 42: NodeStealer 2.0 Targets Facebook Business Accounts](https://unit42.paloaltonetworks.com/nodestealer-2-targets-facebook-business/)
- [eSentire: Delivery of DuckTail Payloads Masquerading as Job PDFs](https://www.esentire.com/blog/ducktail-and-hawkeyes)
