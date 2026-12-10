---
title: "McAfee Cerberus MaaS 安卓木马仿冒 Flash Player 诱骗无障碍与 30 家银行覆盖层窃密"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "Android"
subtypes: ["A1", "A5", "A7"]
date: "2019-08-15"
source_vendor: "McAfee"
source_url: "https://www.mcafee.com/blogs/privacy-identity-protection/cerberus-banking-trojan/"
hop: "Hop 240A-240B"
schema_version: "v2.3"
tags: ["高危权限诱导", "Android", "A1", "A5", "A7", "Hop240"]
---

# McAfee Cerberus MaaS 安卓木马仿冒 Flash Player 诱骗无障碍与 30 家银行覆盖层窃密

> **平台**：Android ｜ **高危权限诱导子类**：`A1 / A5 / A7` ｜ **披露日期**：2019-08-15 ｜ **一手来源**：[The Cerberus Banking Trojan: 3 Tips to Secure Your Financial Data - McAfee](https://www.mcafee.com/blogs/privacy-identity-protection/cerberus-banking-trojan/)（McAfee）

## 1. §0 诱骗环节与行为序列

Cerberus 作为对外出租的安卓银行木马即服务（MaaS），感染后先隐藏自身桌面图标，随后将无障碍服务伪装为“Flash Player Service”诱导受害者手动开启；一旦获权即向 C2 注册上线，针对 30 家目标银行应用精准投放远程仿冒登录覆盖层，同步劫持短信验证码、窃取通讯录并支持远程截屏与设备接管。

- **典型诱饵与交互链**：安装后隐藏应用图标 -> 伪装 Flash Player Service 诱导开启无障碍 -> 监听 30 款银行应用启动弹出假登录覆盖层 -> 同步劫持短信 OTP。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 静态识别同时具备隐藏启动器图标、伪装 Flash Player 无障碍服务标签及内置目标银行覆盖层列表的木马样本。 |
| **HSDR（运行时行为检测与阻断）** | 阻断隐藏图标进程在开启无障碍服务后立即对银行应用绘制全屏覆盖窗口并拦截短信收发。 |
| **page-tagger（界面/语义识别）** | 对以“Flash Player Service”等过时或无关服务名义诱导开启无障碍的引导页实施高危视觉与文本标记。 |
| **3B Agent（端侧智能体研判与提示）** | 当后台隐藏图标应用请求无障碍服务或在金融应用前台叠加未知窗口时，主动介入并引导卸载。 |

## 3. 一手参考来源

- [The Cerberus Banking Trojan: 3 Tips to Secure Your Financial Data - McAfee](https://www.mcafee.com/blogs/privacy-identity-protection/cerberus-banking-trojan/) — McAfee（2019-08-15）
