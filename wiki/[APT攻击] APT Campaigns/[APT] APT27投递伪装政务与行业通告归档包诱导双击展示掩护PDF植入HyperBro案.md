---
title: "[APT] APT27投递伪装政务与行业通告归档包诱导双击展示掩护PDF植入HyperBro案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "东亚、东南亚与中东"
date: "2023-10"
hop: "Hop-80B"
ui_self_check: "受害者在办公邮件与解压文件夹界面中，被伪装卫生防疫、使馆或行业龙头通告的标题吸引，手动解压归档包并双击伪装文档图标的启动程序，在阅览前台正常PDF掩护文件时被侧加载植入后门。"
---

# [APT] APT27投递伪装政务与行业通告归档包诱导双击展示掩护PDF植入HyperBro案

## 0. §四.4 界面诱骗一句话自检
> 受害者在办公邮件与解压文件夹界面中，被伪装卫生防疫、使馆或行业龙头通告的标题吸引，手动解压归档包并双击伪装文档图标的启动程序，在阅览前台正常PDF掩护文件时被侧加载植入后门。

## 1. 事件摘要与核心载体
APT27向政府外交与重点机构发送伪装防疫及业务通告的压缩包，诱导双击伪装文档图标程序弹出正常掩护PDF，后台通过白加黑侧加载植入HyperBro后门。

## 2. 端侧交互行为链（4 阶段）
1. 鱼叉邮件投递伪装政务使馆或重点行业通告的压缩归档包 → 2. 目标人员解压归档并双击伪装成业务文档图标的启动项 → 3. 前台立即弹出正常的PDF掩护公文消除受害者怀疑 → 4. 后台利用合法签名白程序侧加载恶意动态库运行HyperBro后门

## 3. 权威披露原话与界面诱骗信号
> By presenting a normal looking PDF while covertly running malware in the background, the chances of the victim growing suspicious are minimized.

## 4. 3B Agent 端侧防御与检测要点
检测压缩包目录中合法签名程序侧加载未签名动态库的行为，关联审计同步弹出掩护文档的异常进程链。

## 5. 权威一手信源
- [Uncovering DRBControl: Inside the Cyberespionage Campaign Targeting Gambling Operations - Trend Micro](https://documents.trendmicro.com/assets/white_papers/wp-uncovering-DRBcontrol.pdf)
- [Iron Tiger APT Updates Toolkit With Evolved SysUpdate Malware - Trend Micro](https://www.trendmicro.com/en_us/research/21/d/iron-tiger-apt-updates-toolkit-with-evolved-sysupdate-malware-va.html)
