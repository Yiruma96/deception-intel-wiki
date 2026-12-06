---
title: "[事件] BrazKing伪装系统安全更新诱开无障碍并实时拉取巴西网银覆盖层"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-58A"
region: "巴西"
date: "2021-11"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-58A"
  - "端侧界面诱骗"
---

# [事件] BrazKing伪装系统安全更新诱开无障碍并实时拉取巴西网银覆盖层

## 0. §四.4 界面诱骗一句话自检

> 受害者在假安全更新网页被诱导侧载安装并开启无障碍权限，随后在巴西网银应用前台被远端实时下发的高仿覆盖层诱导输入登录密码与二次验证码。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58A` ｜ **活跃地区**：巴西 ｜ **时间**：`2021-11`
- **核心摘要**：BrazKing针对巴西银行用户，借虚假系统安全更新网页诱导侧载并开启无障碍权限，随后由远端实时下发与前台银行应用匹配的伪造覆盖层，结合击键记录窃取密码与二次验证码。

## 2. 端侧用户诱导行为链（四步法）

1. 通过社工消息引导访问假安全警报网页并诱导侧载APK → 2. 诱骗用户开启无障碍服务权限并阻止卸载与恢复出厂 → 3. 持续上报前台界面状态并由远端服务器实时下发匹配银行的假覆盖层 → 4. 窃取登录密码与二次验证码后接管设备发起欺诈转账

## 3. 一手通报与诱骗话术原话

> It turns out that its developers have been working on making the malware more agile than before, moving its core overlay mechanism to pull fake overlay screens from the command-and-control (C2) server in real-time.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应默认禁止侧载应用启用无障碍权限，并对无障碍服务创建覆盖窗口及阻止用户进入设置卸载的行为进行高优先级拦截。

## 5. 一手核验信源

1. [More Stealthier Version of BrazKing Android Malware Spotted in the Wild - The Hacker News (IBM X-Force)](https://thehackernews.com/2021/11/more-stealthier-version-of-brazking.html)
2. [Android malware BrazKing returns - Infosec Institute](https://www.infosecinstitute.com/resources/malware-analysis/android-malware-brazking-returns/)
