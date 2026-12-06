---
title: "[事件] Interlock 勒索团伙借 FileFix 与假更新弹窗入侵企业"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-59A"
region: "北美/欧洲"
date: "2025-07"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-59A"
  - "端侧界面诱骗"
---

# [事件] Interlock 勒索团伙借 FileFix 与假更新弹窗入侵企业

## 0. §四.4 界面诱骗一句话自检

> 受害者在被篡改的合法网页假人机验证或假更新弹窗中，被ClickFix/FileFix步骤指引诱导将剪贴板恶意命令粘贴至运行框或资源管理器地址栏执行，植入勒索前置后门。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59A` ｜ **活跃地区**：北美/欧洲 ｜ **时间**：`2025-07`
- **核心摘要**：Interlock 勒索团伙在被黑网站植入假浏览器更新与假验证码，并升级采用 FileFix 诱导用户在资源管理器地址栏粘贴执行恶意命令，投放自定义后门、窃密木马并实施双重勒索。

## 2. 端侧用户诱导行为链（四步法）

1. 受害者访问被篡改合法站点触发假安全软件/浏览器更新或假人机验证弹窗 → 2. 页面借 ClickFix 或 FileFix 指引将恶意命令写入剪贴板 → 3. 诱导用户在运行框或文件资源管理器地址栏粘贴并回车执行 → 4. 拉取自定义后门、Lumma/Berserk 窃密器并推进内网横向移动与勒索加密

## 3. 一手通报与诱骗话术原话

> In early 2025 the operators adopted the ClickFix technique, tricking users into pasting malicious commands from a fake CAPTCHA.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

在终端通过组策略限制非必要脚本与资源管理器地址栏命令调用，并对异常网页剪贴板写入及外部隧道通信实施拦截告警。

## 5. 一手核验信源

1. [Interlock Ransomware: Evolving Under the Radar with ClickFix - Sekoia](https://www.sekoia.com/blog/interlock-ransomware-evolving-under-the-radar)
2. [#StopRansomware: Interlock (AA25-203A) - CISA](https://www.cisa.gov/news-events/cybersecurity-advisories/aa25-203a)
3. [ClickFix Attack: Variants, Detection & How It Works - Huntress](https://www.huntress.com/blog/dont-sweat-clickfix-techniques)
