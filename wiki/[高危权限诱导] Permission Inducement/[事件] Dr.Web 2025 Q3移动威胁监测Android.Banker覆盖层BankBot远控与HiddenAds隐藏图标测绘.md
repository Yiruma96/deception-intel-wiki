---
title: "Dr.Web 2025 Q3 移动威胁监测：Android.Banker 覆盖层、BankBot 远控与 HiddenAds 隐藏图标测绘"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "Android"
subtypes: ["A1", "A5", "A7"]
date: "2025-10-01"
source_vendor: "Doctor Web"
source_url: "https://news.drweb.com/show/?i=15060&lng=en"
hop: "Hop 241A-241B"
schema_version: "v2.3"
tags: ["高危权限诱导", "Android", "A1", "A5", "A7", "Hop241"]
---

# Dr.Web 2025 Q3 移动威胁监测：Android.Banker 覆盖层、BankBot 远控与 HiddenAds 隐藏图标测绘

> **平台**：Android ｜ **高危权限诱导子类**：`A1 / A5 / A7` ｜ **披露日期**：2025-10-01 ｜ **一手来源**：[Doctor Web's Q3 2025 review of virus activity on mobile devices - Dr.Web](https://news.drweb.com/show/?i=15060&lng=en)（Doctor Web）

## 1. §0 诱骗环节与行为序列

Doctor Web 2025 Q3 移动安全监测显示，Android.Banker 仍居金融木马首位，通过仿冒真实银行界面弹出钓鱼覆盖窗口并拦截短信验证码盗取账户；Android.BankBot 检出量环比上升 18.91%，除拦截确认码外还支持远程指令接管设备；基于 SpyNote 源码演化的 Android.SpyMax 持续活跃；而 Android.HiddenAds 与 Android.FakeApp 则分别通过安装后隐藏桌面图标与伪装正常应用加载欺诈博彩站点实施持久驻留与变现。

- **典型诱饵与交互链**：伪装实用工具或金融应用诱骗安装 -> HiddenAds 隐藏桌面图标防卸载，Banker/BankBot 弹出仿冒银行覆盖窗并拦截确认短信。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 针对 BankBot、SpyMax（SpyNote 变种）及安装后动态禁用 Launcher Activity 的隐藏图标样本建立静态识别规则。 |
| **HSDR（运行时行为检测与阻断）** | 拦截非官方金融应用绘制仿冒银行登录覆盖窗、监听拦截短信确认码及在后台执行远程控制指令的行为。 |
| **page-tagger（界面/语义识别）** | 标记伪装正常工具却在运行时跳转欺诈金融/博彩网页的 FakeApp 界面以及高仿真银行钓鱼覆盖层。 |
| **3B Agent（端侧智能体研判与提示）** | 在发现新装应用立即隐藏桌面图标并同时请求无障碍或短信权限时，直接判定为高危驻留型木马并引导清除。 |

## 3. 一手参考来源

- [Doctor Web's Q3 2025 review of virus activity on mobile devices - Dr.Web](https://news.drweb.com/show/?i=15060&lng=en) — Doctor Web（2025-10-01）
