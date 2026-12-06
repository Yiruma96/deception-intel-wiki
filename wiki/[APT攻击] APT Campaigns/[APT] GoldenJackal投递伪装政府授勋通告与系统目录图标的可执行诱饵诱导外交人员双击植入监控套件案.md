---
title: "[APT] GoldenJackal投递伪装政府授勋通告与系统目录图标的可执行诱饵诱导外交人员双击植入监控套件案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "中东、南亚与欧洲外交机构"
date: "2023-05"
hop: "Hop-76B"
ui_self_check: "外交与政府人员在打开鱼叉邮件附件或移动存储设备界面时，被顶着系统文件夹或授勋公文图标的可执行诱饵迷惑，误以为点击进入子目录或阅读通告而双击运行间谍套件并同时看到掩护文档。"
---

# [APT] GoldenJackal投递伪装政府授勋通告与系统目录图标的可执行诱饵诱导外交人员双击植入监控套件案

## 0. §四.4 界面诱骗一句话自检
> 外交与政府人员在打开鱼叉邮件附件或移动存储设备界面时，被顶着系统文件夹或授勋公文图标的可执行诱饵迷惑，误以为点击进入子目录或阅读通告而双击运行间谍套件并同时看到掩护文档。

## 1. 事件摘要与核心载体
卡巴斯基与ESET披露专门针对政府及使领馆的间谍组织行动，攻击者将恶意可执行程序伪装成政务薪酬通告、PDF图标或Windows系统文件夹图标，当受害者双击试图浏览目录或公文时，程序一边弹出真实掩护文件一边在后台部署跨网摆渡与窃密工具集。

## 2. 端侧交互行为链（4 阶段）
1. 通过鱼叉邮件或移动介质投递伪装政府通告与系统文件夹图标的可执行程序 → 2. 目标人员误以为打开普通目录或PDF红头文件而在界面双击图标 → 3. 程序前台立即打开真实公文或资源管理器目录窗口消除异常感 → 4. 后台静默安装定制窃密组件抓取本地敏感公文、密钥与离线介质文件

## 3. 权威披露原话与界面诱骗信号
> Moreover, JackalWorm uses an icon mimicking a Windows directory, tricking the user into executing the malware when trying to access a directory.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体应对图标资源仿冒系统标准文件夹或办公文档但实为二进制可执行程序的文件双击动作进行高敏拦截。

## 5. 权威一手信源
- [GoldenJackal APT group: quietly stalking government and diplomatic entities - Kaspersky Securelist](https://securelist.com/goldenjackal-apt-group/109677/)
- [Mind the (air) gap: GoldenJackal gooses government guardrails - ESET Research](https://www.eset.com/blog/en/research/mind-air-gap-goldenjackal-gooses-government-guardrails/)
