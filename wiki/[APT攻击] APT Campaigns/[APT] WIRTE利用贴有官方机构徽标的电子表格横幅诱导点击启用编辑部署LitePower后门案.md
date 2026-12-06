---
title: "[APT] WIRTE利用贴有官方机构徽标的电子表格横幅诱导点击启用编辑部署LitePower后门案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "中东（巴勒斯坦 / 约旦 / 黎巴嫩 / 埃及等）"
date: "2021-11"
hop: "Hop-72B"
ui_self_check: "中东外交、金融与律所人员打开贴有官方部委或银行徽标的Excel表格后，按首屏引导横幅点击启用编辑与启用内容按钮，在界面自动切换显示真实公文表掩护的同时触发隐藏宏落地LitePower后门。"
---

# [APT] WIRTE利用贴有官方机构徽标的电子表格横幅诱导点击启用编辑部署LitePower后门案

## 0. §四.4 界面诱骗一句话自检
> 中东外交、金融与律所人员打开贴有官方部委或银行徽标的Excel表格后，按首屏引导横幅点击启用编辑与启用内容按钮，在界面自动切换显示真实公文表掩护的同时触发隐藏宏落地LitePower后门。

## 1. 事件摘要与核心载体
卡巴斯基披露WIRTE组织针对中东外交与金融机构发送定制Excel诱饵，首屏展示受保护徽标提示页诱导点击“启用编辑”，恶意VBA宏随即隐藏引导页并展开真实公文表消除戒心，后台无特权驻留LitePower下载器。

## 2. 端侧交互行为链（4 阶段）
1. 投递贴合中东财政税务通告或外交议题的定制Excel电子表格邮件 → 2. 首屏展示官方徽标引导横幅诱导目标点击启用编辑与启用内容按钮 → 3. 宏代码立即隐藏引导工作表并取消隐藏真实公文掩护表同时检测沙箱环境 → 4. 利用用户态组件劫持持久化脚本并拉取LitePower后门

## 3. 权威披露原话与界面诱骗信号
> Initially, they will hide the main spreadsheet that requested the user to enable editing, then unhide a secondary spreadsheet that contains the decoy, to avoid raising suspicion.

## 4. 3B Agent 端侧防御与检测要点
全面阻断互联网来源Excel文档的宏执行，端侧智能体重点检测启用宏瞬间切换工作表可见性的典型视觉诱骗模式。

## 5. 权威一手信源
- [Public report on attacks in Middle East we attribute to WIRTE APT | Kaspersky Securelist](https://securelist.com/wirtes-campaign-in-the-middle-east-living-off-the-land-since-at-least-2019/105044/)
