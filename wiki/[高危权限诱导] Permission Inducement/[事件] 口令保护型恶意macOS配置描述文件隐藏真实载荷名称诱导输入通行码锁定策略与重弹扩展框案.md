---
title: "[事件] 口令保护型恶意macOS配置描述文件隐藏真实载荷名称诱导输入通行码锁定策略与重弹扩展框案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2021-05"
hop: "Hop-90A"
ui_self_check: "受害者在Mac上被网页诱导暂存并打开受口令保护（Guarded Profile）的配置描述文件，面板仅显示一串数字编号隐藏恶意内容，诱导输入网页提供的口令与本机管理员密码批准安装后每数分钟重弹扩展授权窗。"
---

# [事件] 口令保护型恶意macOS配置描述文件隐藏真实载荷名称诱导输入通行码锁定策略与重弹扩展框案

## 0. §四.4 界面诱骗一句话自检
> 受害者在Mac上被网页诱导暂存并打开受口令保护（Guarded Profile）的配置描述文件，面板仅显示一串数字编号隐藏恶意内容，诱导输入网页提供的口令与本机管理员密码批准安装后每数分钟重弹扩展授权窗。

## 1. 事件摘要与核心载体
Apple企业管理与安全社区披露攻击者滥用加密口令保护型配置描述文件（Passphrase-Guarded mobileconfig）实施双层视觉欺骗：未输入口令前macOS描述文件预览页仅展示纯数字编号而不暴露内部恶意代理或浏览器锁定载荷名称；网页话术诱骗用户先填入页面给出的“验证码口令”再输入Mac本机管理员密码完成安装，由于系统将用户亲手输密安装的描述文件视为合法受管配置，传统杀软无法自动移除且会高频弹窗逼迫启用恶意Safari扩展。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼升级页下发经口令加密保护的mobileconfig配置描述文件并展示解锁数字码 → 2. 用户在系统设置打开描述文件时界面隐藏真实载荷详情仅显示数字代号降低戒心 → 3. 诱导用户依次输入网页通行码与本机管理员账号密码亲手将描述文件标记为受信任受管策略 → 4. 锁定浏览器设置并每隔数分钟循环弹出Safari扩展启用提示框逼迫用户点击允许

## 3. 权威披露原话与界面诱骗信号
> A configuration profile guarded with a passphrase won't display the actual profile name—just a number—until the passphrase is entered, and once the user enters their macOS username and password to install the mobileconfig, macOS treats it as legitimate while repeatedly prompting to allow Safari extensions.

## 4. 3B Agent 端侧防御与检测要点
在端侧结合SG + page-tagger对网页引导安装且启用口令隐藏Payload明细的非企业MDM描述文件实施强拦截，并监控描述文件安装后高频重弹Safari扩展授权框的骚扰链。

## 5. 权威一手信源
- [Passphrase-Guarded Malicious macOS Configuration Profiles and Safari Extension Prompt Loops](https://www.reddit.com/r/applehelp/comments/n5kges/is_this_a_virus_why_does_it_pop_up_every_couple/)
- [Removing Unknown SafeFinder Configuration Profiles and Safari Extensions on Mac](https://discussions.apple.com/thread/251224282)
