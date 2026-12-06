---
title: "[APT] APT32借伪装文档图标与加密诱饵在Windows及macOS植入木马"
category: "[APT攻击] APT Campaigns"
prefix: "[APT]"
hop: "Hop-66B"
region: "越南 / 东南亚"
date: "2021-01"
created: "2026-12-06"
tags:
  - "APT攻击"
  - "Hop-66B"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] APT32借伪装文档图标与加密诱饵在Windows及macOS植入木马

## 0. §四.4 界面诱骗一句话自检

> 受害者在Windows邮件附件或macOS Finder文件夹界面中，被伪装为Word文档图标及含不可见字符的.doc文件名诱导，双击恶意可执行包触发木马执行并弹出密码保护诱饵文档掩人耳目。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-66B` ｜ **活跃地区**：越南 / 东南亚 ｜ **时间**：`2021-01`
- **核心摘要**：APT32针对东南亚媒体与企业发送伪装Word图标的恶意程序，在macOS用不可见字符伪装.doc并在Windows弹出密码保护诱饵文档掩护，诱骗双击后静默植入后门。

## 2. 端侧用户诱导行为链（四步法）

1. 向东南亚媒体与企业发送伪装业务文档的钓鱼邮件或压缩包链接 → 2. 受害者在系统界面看到Word图标的恶意程序或伪装.doc的macOS应用包 → 3. 双击打开后弹出需输入密码的诱饵文档转移受害者注意力 → 4. 后台静默释放并建立持久化LaunchAgent或注册表项植入OceanLotus后门

## 3. 一手通报与诱骗话术原话

> ALL tim nha Chi Ngoc Canada.doc — 请解压后双击查看完整文档内容。

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

在macOS严格保持Gatekeeper开启并审查非签名应用包，在Windows终端拦截带文档图标的可执行程序启动。

## 5. 一手核验信源

1. [ESET WeLiveSecurity: OceanLotus ships new backdoor using old tricks](https://www.welivesecurity.com/2018/03/13/oceanlotus-ships-new-backdoor/)
2. [Trend Micro: Backdoor Malware for macOS Found to Connect with OceanLotus](https://www.trendmicro.com/ja_jp/research/21/a/backdoor-malware-for-macos-found-to-connect-with-the-cyber-criminal-group-oceanlotus.html)
