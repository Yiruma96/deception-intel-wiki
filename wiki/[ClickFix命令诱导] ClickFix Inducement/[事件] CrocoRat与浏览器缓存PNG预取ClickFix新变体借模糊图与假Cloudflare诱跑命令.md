---
title: "[事件] CrocoRat与浏览器缓存PNG预取ClickFix新变体借模糊图与假Cloudflare诱跑命令"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-57-Daily"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: false
region: "全球Windows终端"
date: "2026-10"
ui_self_check: "受害者在拼写仿冒域名打开的模糊电路/文档背景页看到带伪造Cloudflare徽标的reCAPTCHA验证框，按指示复制粘贴命令至运行框执行，静默触发DNS TXT查询或直接执行预先缓存为PNG图片的恶意脚本。"
tags:
  - "Hop-57-Daily"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] CrocoRat与浏览器缓存PNG预取ClickFix新变体借模糊图与假Cloudflare诱跑命令

## 0. §四.4 界面诱骗一句话自检
> 受害者在拼写仿冒域名打开的模糊电路/文档背景页看到带伪造Cloudflare徽标的reCAPTCHA验证框，按指示复制粘贴命令至运行框执行，静默触发DNS TXT查询或直接执行预先缓存为PNG图片的恶意脚本。

## 1. 事件摘要与核心载体
Dark Reading 2026 年 10 月综合 Flare 与微软威胁情报披露 ClickFix 最新载荷隐匿演进：其一为 CrocoRat 行动在模糊背景页叠加假 Cloudflare/reCAPTCHA 弹窗，诱导粘贴命令查询 DNS TXT 记录隐匿 PowerShell 载荷；其二为攻击网页在用户点击复制前，先将恶意脚本伪装成 PNG 图片静默预取进浏览器本地缓存，绕过运行框字符长度限制与网络网关检查。

## 2. 端侧交互行为链（4 阶段）
1. 访客误入拼写近似域名落地页，页面展示模糊文档/图纸背景并预取伪装 PNG 的恶意脚本至浏览器缓存 → 2. 弹出带伪造 Cloudflare 徽标的假 reCAPTCHA 验证复选框 → 3. 勾选后诱导用户按 `Win+R` 粘贴执行短命令（查询 DNS TXT 或直接读取本地浏览器缓存中的伪 PNG 脚本） → 4. 无明显二次外联下载即在内存激活 CrocoRat 等远控与加密窃密木马。

## 3. 权威披露原话与界面诱骗信号
> When a user is later tricked into executing the malicious command, the cached website content is already on the device, loaded, and ready to be executed.

## 4. 3B Agent 端侧防御与检测要点
端侧 3B Agent 重点监控运行框/PowerShell 进程读取 `%LOCALAPPDATA%` 浏览器缓存目录（Cache_Data）或调用 `nslookup`/`Resolve-DnsName` 解析 TXT 记录并管道交付执行的无下载特征链。

## 5. 权威一手信源
- [Dark Reading: ClickFix Attacks Evolve with CrocoRat DNS TXT & Browser Cache PNG](https://www.darkreading.com/cyberattacks-data-breaches/clickfix-attacks-evolve-better-hide-malicious-payloads)
- [Aviatrix Threat Research: ClickFix Payload Hiding Techniques 2026](https://aviatrix.ai/threat-research-center/clickfix-attacks-evolve-hide-malicious-payloads-2026/)
