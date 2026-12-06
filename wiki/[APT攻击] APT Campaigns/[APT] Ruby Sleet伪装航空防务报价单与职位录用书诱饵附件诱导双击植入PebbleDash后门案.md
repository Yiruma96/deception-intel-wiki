---
title: "[APT] Ruby Sleet伪装航空防务报价单与职位录用书诱饵附件诱导双击植入PebbleDash后门案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "韩国 / 俄罗斯 / 欧美"
date: "2024-11"
hop: "Hop-72B"
ui_self_check: "防务与航空航天机构人员在邮件客户端界面被伪装成合作报价单、招聘通知或科研指南的附件标题话术欺骗，主动双击打开诱饵压缩包内的脚本释放器，在弹出正常掩护文档的同时触发后台木马驻留。"
---

# [APT] Ruby Sleet伪装航空防务报价单与职位录用书诱饵附件诱导双击植入PebbleDash后门案

## 0. §四.4 界面诱骗一句话自检
> 防务与航空航天机构人员在邮件客户端界面被伪装成合作报价单、招聘通知或科研指南的附件标题话术欺骗，主动双击打开诱饵压缩包内的脚本释放器，在弹出正常掩护文档的同时触发后台木马驻留。

## 1. 事件摘要与核心载体
微软披露朝鲜关联防务间谍簇Ruby Sleet（CERIUM）向航空航天及国防研发机构投递伪装产品报价单、职位录用书的压缩附件，诱导人员双击脚本释放器，前台即时弹出合法掩护文档降低戒心，后台静默解码执行PebbleDash后门。

## 2. 端侧交互行为链（4 阶段）
1. 向航空防务机构发送伪装产品报价单或职位邀约的定向鱼叉邮件 → 2. 诱导目标下载压缩附件并双击伪装办公文档名称的脚本释放器 → 3. 终端前台即时打开合法掩护文档迷惑受害者视线 → 4. 后台静默解码执行PebbleDash后门与定制加密隧道组件

## 3. 权威披露原话与界面诱骗信号
> The malicious files are often disguised as product quotations, job offers, information guides, surveys, government documents, and personal photos.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体应拦截压缩包内双扩展名及脚本释放器执行行为，检测前台弹出办公文档同时后台调用解码工具与自启动注册表的异常进程树。

## 5. 权威一手信源
- [Microsoft shares latest intelligence on North Korean and Chinese threat actors at CYBERWARCON](https://www.microsoft.com/en-us/security/blog/2024/11/22/microsoft-shares-latest-intelligence-on-north-korean-and-chinese-threat-actors-at-cyberwarcon/)
