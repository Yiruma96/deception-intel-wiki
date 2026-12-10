---
title: "McAfee 安卓 Chrome 恶意网页通知权限诱导与假病毒告警重定向下载链"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "Android"
subtypes: ["A4", "A2"]
date: "2022-02-25"
source_vendor: "McAfee Labs"
source_url: "https://www.mcafee.com/blogs/other-blogs/mcafee-labs/why-am-i-getting-all-these-notifications-on-my-phone/"
hop: "Hop 240A-240B"
schema_version: "v2.3"
tags: ["高危权限诱导", "Android", "A4", "A2", "Hop240"]
---

# McAfee 安卓 Chrome 恶意网页通知权限诱导与假病毒告警重定向下载链

> **平台**：Android ｜ **高危权限诱导子类**：`A4 / A2` ｜ **披露日期**：2022-02-25 ｜ **一手来源**：[Why Am I Getting All These Notifications on my Phone? | McAfee Blog](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/why-am-i-getting-all-these-notifications-on-my-phone/)（McAfee Labs）

## 1. §0 诱骗环节与行为序列

恶意站点在安卓 Chrome 浏览器中利用“Just one more step! Click Allow to continue”等误导性图文诱导用户点击站点通知权限弹窗的“允许”。获权后站点持续向手机通知栏轰炸伪装为系统或杀毒软件的假病毒感染告警；受害者点击通知后被跳转至仿冒告警页，无论点击“取消”还是“立即更新”均强制重定向至推广或恶意应用下载页，借恐吓变现并植入风险软件。

- **典型诱饵与交互链**：网页以“Just one more step! Click Allow to continue”诱骗开启 Chrome 通知权限 -> 持续推送假病毒告警通知 -> 点击取消或更新均强跳下载页。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 建立恶意推送通知域名黑名单及“取消/更新同跳转”欺骗性前端脚本静态特征库。 |
| **HSDR（运行时行为检测与阻断）** | 限制高风险陌生域名在短期内高频推送含“病毒/感染/立即清理”恐吓关键词的系统通知，阻断异常跳转。 |
| **page-tagger（界面/语义识别）** | 精准识别要求用户点击浏览器通知“允许”以继续播放或通过人机验证的诱导性网页遮罩。 |
| **3B Agent（端侧智能体研判与提示）** | 在用户收到高频伪装系统安全告警的浏览器推送时，直接揭示真实来源域名并提供一键撤销站点通知权限入口。 |

## 3. 一手参考来源

- [Why Am I Getting All These Notifications on my Phone? | McAfee Blog](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/why-am-i-getting-all-these-notifications-on-my-phone/) — McAfee Labs（2022-02-25）
