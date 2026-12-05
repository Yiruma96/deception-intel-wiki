---
title: "[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-51A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "韩国/涉朝智库"
date: "2024-06"
ui_self_check: "受害者在韩文仿冒媒体邮件中，被“审阅文稿”话术诱导打开 CHM 帮助文档触发恶意 Shortcut 快捷方式。"
tags:
  - "Hop-51A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密

## 0. §四.4 界面诱骗一句话自检
> 受害者在韩文仿冒媒体邮件中，被“审阅文稿”话术诱导打开 CHM 帮助文档触发恶意 Shortcut 快捷方式。

## 1. 事件摘要与核心载体
SentinelOne 披露朝鲜 APT43（Kimsuky）冒充 Daily NK 首席执行官发送韩文约稿/审稿鱼叉邮件，附件包含伪装文稿的 `.chm` 编译帮助文件，打开点击即触发内嵌 Shortcut 控件运行 VBS 窃密。

## 2. 端侧交互行为链（4 阶段）
1. 收到冒充 Daily NK 负责人的韩文约稿邮件 → 2. 解压打开附带的 CHM 帮助文档 → 3. 点击文档界面触发内嵌 Shortcut 控件 → 4. 后台静默执行 VBS 脚本搜集系统情报。

## 3. 权威披露原话与界面诱骗信号
> request the recipient to review an attached document claiming to be authored by Lee Kwang-baek, the CEO of Daily NK

## 4. 3B Agent 端侧防御与检测要点
端侧默认禁用外部下载或邮件附件中的 `.chm` 文件关联执行，高危智库强化邮件外部发件人核验。

## 5. 权威一手信源
- [SentinelOne Labs: Kimsuky Tailored Reconnaissance Toolkit](https://www.sentinelone.com/labs/kimsuky-ongoing-campaign-using-tailored-reconnaissance-toolkit/)
