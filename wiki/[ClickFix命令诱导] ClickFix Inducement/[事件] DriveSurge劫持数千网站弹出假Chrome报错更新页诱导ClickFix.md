---
title: "[事件] DriveSurge劫持数千网站弹出假Chrome报错更新页诱导ClickFix"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-63B"
region: "全球"
date: "2026-05"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-63B"
  - "端侧界面诱骗"
---

# [事件] DriveSurge劫持数千网站弹出假Chrome报错更新页诱导ClickFix

## 0. §四.4 界面诱骗一句话自检

> 受害者在访问被入侵的合法网站时，遭遇高仿Chrome或Edge浏览器报错与更新覆盖弹窗，被诱导复制粘贴修复指令从而在本地静默植入信息窃取器或远控木马。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63B` ｜ **活跃地区**：全球 ｜ **时间**：`2026-05`
- **核心摘要**：2026年5月Silent Push披露新兴初始访问代理DriveSurge，利用zTDS劫持数千合法网站，按浏览器类型精准投放假Chrome/Edge更新与ClickFix报错弹窗，按装机量分销受害主机。

## 2. 端侧用户诱导行为链（四步法）

1. 访问被DriveSurge植入恶意脚本的合法网站 → 2. zTDS按指纹重定向至假浏览器报错或更新页 → 3. 诱导点击修复并粘贴执行剪贴板恶意指令 → 4. 按PPI模式投递下游窃密木马或远控工具

## 3. 一手通报与诱骗话术原话

> Your browser encountered a problem that blocks you from viewing the page. Follow the fix steps to continue.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

浏览器更新与故障修复仅应通过官方内置设置菜单完成，切勿轻信网页内弹出的浏览器异常修复或命令粘贴提示。

## 5. 一手核验信源

1. [Meet DriveSurge: A New Threat Actor Using ClickFix and Fake Update Drive-By Attacks in Thousands of Compromised Sites - Silent Push](https://www.silentpush.com/blog/drivesurge/)
2. [ClickFix: The Social Engineering Technique Hackers Use to Manipulate Victims - Group-IB](https://www.group-ib.com/blog/clickfix-the-social-engineering-technique-hackers-use-to-manipulate-victims/)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] ClickFix_ChromeCriticalVuln_d12447bc]] — 2026-07-20 捕获的 40.4 KB 假浏览器漏洞 ClickFix 页面 `index(2).html`，以 `"Chrome Security Update Required | Critical Vulnerability Found"` 红色警报打开更新模态窗，向剪贴板注入隐藏窗口命令从 `panychurasc0[.]com/ORIGINAL/13.exe` 落盘伪装为 `ChromeSetup.exe` 并立即启动。
