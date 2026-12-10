---
title: "McAfee Android/LeifAccess.A 滥用无障碍自动关闭 Play Protect 与静默刷评链"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "Android"
subtypes: ["A1", "A2"]
date: "2020-03-03"
source_vendor: "McAfee Labs"
source_url: "https://www.mcafee.com/blogs/other-blogs/mcafee-labs/android-leifaccess-a-is-the-silent-fake-reviewer-trojan/"
hop: "Hop 240A-240B"
schema_version: "v2.3"
tags: ["高危权限诱导", "Android", "A1", "A2", "Hop240"]
---

# McAfee Android/LeifAccess.A 滥用无障碍自动关闭 Play Protect 与静默刷评链

> **平台**：Android ｜ **高危权限诱导子类**：`A1 / A2` ｜ **披露日期**：2020-03-03 ｜ **一手来源**：[Android/LeifAccess.A is the Silent Fake Reviewer Trojan | McAfee Blog](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/android-leifaccess-a-is-the-silent-fake-reviewer-trojan/)（McAfee Labs）

## 1. §0 诱骗环节与行为序列

Android/LeifAccess.A 诱导受害者授予无障碍服务权限后，利用 AccessibilityEvent 自动化操作接管设备界面：自动导航至系统安全设置关闭 Google Play Protect 防护，从 Google Play 或 APKPure 静默下载推广应用，在购物/社交/约会类应用中滥用 OAuth 自动创建虚假账号并发表五星刷单评论，同时创建桌面快捷方式与全屏后台广告。

- **典型诱饵与交互链**：诱骗授予无障碍权限 -> 自动模拟点击停用 Google Play Protect -> 静默下载应用并利用无障碍 OAuth 自动建号刷评。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 检测样本代码中硬编码 Play Protect 关闭按钮文本、商店刷评控件 ID 及自动 OAuth 注册序列的特征。 |
| **HSDR（运行时行为检测与阻断）** | 对任何第三方无障碍服务试图操作 Google Play Protect 开关或自动点击应用商店安装/评价按钮的行为实施强阻断。 |
| **page-tagger（界面/语义识别）** | 识别非辅具类应用引导进入无障碍设置的高风险诱导页，并对后台自动切换至商店界面的异常交互告警。 |
| **3B Agent（端侧智能体研判与提示）** | 在检测到安全防护开关（Play Protect）被非人工触摸事件试图关闭时，立即冻结该无障碍服务并提醒用户。 |

## 3. 一手参考来源

- [Android/LeifAccess.A is the Silent Fake Reviewer Trojan | McAfee Blog](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/android-leifaccess-a-is-the-silent-fake-reviewer-trojan/) — McAfee Labs（2020-03-03）
