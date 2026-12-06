---
title: "[事件] 仿冒匈牙利国家能源MVM无边框HTA桌面应用进度条伪装静默下载执行后门案"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
tags: ["密码框诱导", "Windows", "HTA界面伪装", "无边框窗口", "假账单进度条", "能源账单钓鱼", "在野样本"]
family: "MVM_HTA_Phish"
platform: "Windows"
---

# [事件] 仿冒匈牙利国家能源 MVM 无边框 HTA 桌面应用进度条伪装静默下载执行后门案

## 1. 事件概要
2026 年 1 月在野捕获到针对欧洲公用事业用户的桌面界面伪装钓鱼载荷，攻击者以匈牙利国家电力能源公司（`MVM Központ` / `mvmnext.onlineugyintezes`）账单处理客户端为诱饵，利用 Windows `mshta.exe` 宿主渲染无系统标题栏与边框的高仿企业进度条窗口，在前台伪造账单校验动画的同时在后台调用脚本宿主静默拉取远端二阶段载荷并回传主机与用户名遥测。

## 2. 端侧检测启示
桌面端界面欺骗不再局限于传统浏览器网页——无边框 HTA（`border="none" caption="no"`）可彻底隐藏 `mshta.exe` 宿主身份，视觉上与正规企业桌面客户端几乎一致。终端防御需将进程归属校验（窗口宿主 `mshta.exe` vs 界面宣称品牌 `MVM`）与后台脚本派生监测联动，在界面渲染阶段即时阻断。

### 实测在野样本逆向剖析（直接挂载）
- [HTA能源账单伪装钓鱼 (`mvmnext.onlineugyintezes.hta` / `15edeebd`) — 2026-01 无边框高仿MVM桌面进度窗口与静默后台回传实测逆向](samples/[sample]%20HTA_MVM_UtilityPhish_15edeebd.md)
