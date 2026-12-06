---
title: "[事件] 全屏伪造Windows安全更新蓝屏诱导Win+R执行隐写窃密器"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-63B"
region: "全球（欧美为主）"
date: "2025-11"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-63B"
  - "端侧界面诱骗"
---

# [事件] 全屏伪造Windows安全更新蓝屏诱导Win+R执行隐写窃密器

## 0. §四.4 界面诱骗一句话自检

> 受害者在浏览器全屏伪造的Windows系统安全更新蓝屏界面，被“完成95%需安装关键安全更新”话术诱导按下Win+R并粘贴执行剪贴板恶意命令。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63B` ｜ **活跃地区**：全球（欧美为主） ｜ **时间**：`2025-11`
- **核心摘要**：2025年11月Huntress与Malwarebytes披露，攻击者以全屏假Windows更新界面诱骗受害者打开运行框粘贴命令，经PNG像素隐写加载器在内存中释放LummaC2与Rhadamanthys窃密器。

## 2. 端侧用户诱导行为链（四步法）

1. 访问被入侵站点触发全屏假Windows更新动画 → 2. 弹窗提示95%卡顿需手动完成安全更新 → 3. 诱导Win+R粘贴执行剪贴板指令 → 4. 从PNG图像隐写像素解密并内存加载窃密木马

## 3. 一手通报与诱骗话术原话

> Working on updates. Please do not turn off your computer. Part 3 of 3: Check security 95% complete.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

浏览器网页绝不会要求通过Win+R或系统终端执行更新命令，遇到全屏更新提示可按Esc或F11退出标签页核验真伪。

## 5. 一手核验信源

1. [ClickFix Gets Creative: Malware Buried in Images - Huntress](https://www.huntress.com/blog/clickfix-malware-buried-in-images)
2. [New ClickFix wave infects users with hidden malware in images and fake Windows updates - Malwarebytes](https://www.malwarebytes.com/blog/news/2025/11/new-clickfix-wave-infects-users-with-hidden-malware-in-images-and-fake-windows-updates)
