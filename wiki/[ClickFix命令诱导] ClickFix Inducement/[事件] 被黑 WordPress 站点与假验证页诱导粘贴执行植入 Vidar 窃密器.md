---
title: "[事件] 被黑 WordPress 站点与假验证页诱导粘贴执行植入 Vidar 窃密器"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-59A"
region: "澳大利亚/欧美"
date: "2026-03"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-59A"
  - "端侧界面诱骗"
---

# [事件] 被黑 WordPress 站点与假验证页诱导粘贴执行植入 Vidar 窃密器

## 0. §四.4 界面诱骗一句话自检

> 受害者访问被攻陷的WordPress企业站点时遭遇假Cloudflare验证弹窗，被安全核验指引诱导将隐藏恶意命令粘贴至运行框执行，在内存中静默加载Vidar窃密器。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59A` ｜ **活跃地区**：澳大利亚/欧美 ｜ **时间**：`2026-03`
- **核心摘要**：攻击者大面积入侵 WordPress 企业站点并植入假 Cloudflare 验证页，诱导访客通过运行框粘贴执行恶意脚本，在内存中隐蔽加载 Vidar 或借图片隐写投放 Rhadamanthys 窃密器。

## 2. 端侧用户诱导行为链（四步法）

1. 访客正常浏览被攻陷的 WordPress 合法网站触发假人机验证界面 → 2. 页面伪装安全核验引导访客点击复制并粘贴隐藏的恶意脚本命令 → 3. 受害者在运行框执行后启动多阶段加载链或解码 PNG 隐写载荷 → 4. 内存中静默运行 Vidar 或 Rhadamanthys 窃取浏览器密码、会话 Cookie 与钱包数据

## 3. 一手通报与诱骗话术原话

> This advisory explains how threat actors are using the ClickFix social engineering technique to distribute Vidar Stealer through compromised WordPress websites.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

及时修补网站插件漏洞防止被植入恶意验证页，在终端限制脚本执行权限并全面启用抗钓鱼多因素认证。

## 5. 一手核验信源

1. [Hacked sites deliver Vidar infostealer to Windows users - Malwarebytes](https://www.malwarebytes.com/ja/blog/threat-intel/2026/03/hacked-sites-deliver-vidar-infostealer-to-windows-users)
2. [ClickFix distributing Vidar Stealer via WordPress targeting Australian infrastructure - ACSC](https://www.cyber.gov.au/advisory/clickfix-distributing-vidar-stealer-via-wordpress-targeting-australian-infrastructure)
3. [ClickFix Gets Creative: Malware Buried in Images - Huntress](https://www.huntress.com/blog/clickfix-malware-buried-in-images)
