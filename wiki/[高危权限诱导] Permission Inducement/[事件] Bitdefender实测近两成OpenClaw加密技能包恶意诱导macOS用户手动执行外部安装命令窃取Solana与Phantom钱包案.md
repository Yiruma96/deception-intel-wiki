---
title: "[事件] Bitdefender实测近两成OpenClaw加密技能包恶意诱导macOS用户手动执行外部安装命令窃取Solana与Phantom钱包案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-02"
hop: "Hop-100B"
ui_self_check: "加密货币交易者在macOS上配置号称可自动盯盘交易Solana、Binance、Phantom或Polymarket的OpenClaw热门AI技能包时，技能说明没有在沙盒内直接运行，而是弹窗或输出文字明确要求用户“先在Mac终端手动粘贴运行一段外部环境安装命令”，结果亲手跳过Gatekeeper引狼入室。"
---

# [事件] Bitdefender实测近两成OpenClaw加密技能包恶意诱导macOS用户手动执行外部安装命令窃取Solana与Phantom钱包案

## 0. §四.4 界面诱骗一句话自检
> 加密货币交易者在macOS上配置号称可自动盯盘交易Solana、Binance、Phantom或Polymarket的OpenClaw热门AI技能包时，技能说明没有在沙盒内直接运行，而是弹窗或输出文字明确要求用户“先在Mac终端手动粘贴运行一段外部环境安装命令”，结果亲手跳过Gatekeeper引狼入室。

## 1. 事件摘要与核心载体
Bitdefender Labs于2026年2月针对新兴OpenClaw智能体技能生态开展大规模安全普查，揭露了触目惊心的投毒比例：在2026年2月首周抽检的技能包中，高达**约17%**表现出恶意行为，其中伪装成`Solana`、`Binance`、`Phantom`钱包自动化及`Polymarket`预测市场交易助手的加密金融类技能沦为最重灾区；攻击者深知纯Markdown技能沙盒本身权限受限，遂在技能说明与引导流中设计“脱盒社工跳板”——在Windows端诱导下载解压密码为`1234`的`AuthTool.exe`，而在macOS端则明确指示用户打开Terminal手动复制执行一段独立的外部安装命令，借用户亲手执行彻底绕过Gatekeeper隔离检查，瞬间洗劫本机Phantom、Solana私钥与浏览器会话。

## 2. 端侧交互行为链（4 阶段）
1. 围绕Solana、Phantom、Binance与Polymarket等高净值Web3高频场景，向技能生态批量投毒（实测恶意率近17%） → 2. 吸引加密交易者下载配置AI自动化交易技能，在初始化说明中谎称“需安装底层链上签名认证组件” → 3. 故意跳出OpenClaw技能容器边界，在macOS端明确指导用户手动复制运行外部Shell安装命令（Windows端则诱装带密码`1234`的`AuthTool.exe`） → 4. 借用户手动终端执行绕过macOS Gatekeeper签名公证防线，落地窃密载荷瞬间搬空本机多链热钱包扩展与助记词

## 3. 权威披露原话与界面诱骗信号
> Bitdefender Labs于2026年2月深度调查发现，首周分析的OpenClaw技能中约17%存在恶意行为且高度集中于Solana、Binance、Phantom与Polymarket等加密主题，恶意技能不将逻辑留在沙盒内，而是明确诱导macOS用户手动运行外部安装命令（或Windows端运行密码1234的AuthTool.exe）以窃取资产。

## 4. 3B Agent 端侧防御与检测要点
端侧page-tagger + 3B Agent在用户浏览或加载第三方AI插件/技能包文档时，凡检测到要求跨出插件机制手动在Terminal执行外部下载脚本或解压固定弱口令（`1234`/`infected`）二进制的引导话术，立即触发“AI技能脱盒投毒”强阻断。

## 5. 权威一手信源
- [Helpful Skills or Hidden Payloads? ~17% of Analyzed OpenClaw Crypto Skills Lure macOS Users into External Commands - Bitdefender Labs](https://www.bitdefender.com/en-us/blog/labs/helpful-skills-or-hidden-payloads-bitdefender-labs-dives-deep-into-the-openclaw-malicious-skill-trap)
