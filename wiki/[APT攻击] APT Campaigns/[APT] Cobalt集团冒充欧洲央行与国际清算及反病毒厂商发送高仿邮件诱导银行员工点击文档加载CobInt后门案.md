---
title: "[APT] Cobalt集团冒充欧洲央行与国际清算及反病毒厂商发送高仿邮件诱导银行员工点击文档加载CobInt后门案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "欧洲、独联体与亚太金融业"
date: "2018-05"
hop: "Hop-76B"
ui_self_check: "金融机构员工在收到冒充欧洲央行、反垃圾邮件组织或知名安全厂商的紧急合规与安全报告邮件界面中，被点击查阅真实格式清算报告或安全补丁附件的话术诱导，触发远程模板或脚本下载植入模块化侦察后门。"
---

# [APT] Cobalt集团冒充欧洲央行与国际清算及反病毒厂商发送高仿邮件诱导银行员工点击文档加载CobInt后门案

## 0. §四.4 界面诱骗一句话自检
> 金融机构员工在收到冒充欧洲央行、反垃圾邮件组织或知名安全厂商的紧急合规与安全报告邮件界面中，被点击查阅真实格式清算报告或安全补丁附件的话术诱导，触发远程模板或脚本下载植入模块化侦察后门。

## 1. 事件摘要与核心载体
Group-IB与Proofpoint披露跨国金融攻击集团针对多国商业银行与保险机构的密集鱼叉战役，攻击者注册高仿安全厂商与金融组织域名，假冒欧洲央行或清算通知发送嵌有真实报告诱饵的邮件与文档链接，诱导行员打开触发内存侦察后门与桌面视频流监控。

## 2. 端侧交互行为链（4 阶段）
1. 伪造欧洲央行、清算机构或主流安全厂商名义向银行员工发送合规与安全通知邮件 → 2. 诱导收件人点击邮件内文档链接或打开附带的清算报告诱饵文件 → 3. 前台展示真实金融业务报告降低怀疑同时在后台执行脚本拉取模块化加载器 → 4. 驻留内存采集银行内网环境与实时桌面画面以筛选支付网关终端深度渗透

## 3. 权威披露原话与界面诱骗信号
> The malware was delivered through high-quality phishing emails with real reports from the SWIFT system attached.

## 4. 3B Agent 端侧防御与检测要点
端侧安全代理应校验金融监管及安全厂商来信域名真伪，阻断办公文档打开时静默拉取远程脚本或加载未知内存模块的异常链路。

## 5. 权威一手信源
- [Cobalt Renaissance: New Attacks on Financial Institutions - Group-IB Blog](https://www.group-ib.com/blog/renaissance/)
- [New modular downloaders fingerprint systems - Part 3: CobInt - Proofpoint](https://www.proofpoint.com/us/threat-insight/post/new-modular-downloaders-fingerprint-systems-part-3-cobint)
