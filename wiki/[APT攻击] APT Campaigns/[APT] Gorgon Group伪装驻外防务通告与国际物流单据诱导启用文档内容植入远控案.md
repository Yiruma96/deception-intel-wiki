---
title: "[APT] Gorgon Group伪装驻外防务通告与国际物流单据诱导启用文档内容植入远控案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "英美俄西及巴基斯坦"
date: "2018-08"
hop: "Hop-80B"
ui_self_check: "受害者在邮件客户端与办公软件界面中，被冒充军方高官的防务安全通告或国际快递回执话术诱导，打开附件文档并点击启用内容按钮，在浏览前台新闻掩护文档时触发远控木马植入。"
---

# [APT] Gorgon Group伪装驻外防务通告与国际物流单据诱导启用文档内容植入远控案

## 0. §四.4 界面诱骗一句话自检
> 受害者在邮件客户端与办公软件界面中，被冒充军方高官的防务安全通告或国际快递回执话术诱导，打开附件文档并点击启用内容按钮，在浏览前台新闻掩护文档时触发远控木马植入。

## 1. 事件摘要与核心载体
Gorgon Group向英美俄西驻外机构发送伪装政府安全通告与物流单据的办公文档，诱导点击启用内容触发恶意宏，弹出掩护新闻同时植入远控木马。

## 2. 端侧交互行为链（4 阶段）
1. 冒充军政人员或物流机构发送防务及货运主题办公文档 → 2. 收件人打开附件并在顶部安全栏点击启用内容 → 3. 前台自动下载并展示真实时政新闻文档麻痹用户 → 4. 后台关闭自带防护并注入部署NanoCore等远控木马

## 3. 权威披露原话与界面诱骗信号
> The infection process not only downloads and executes a payload, but it also downloads and opens a decoy document to lower the recipient's suspicions of the entire process.

## 4. 3B Agent 端侧防御与检测要点
拦截外部办公文档通过宏或嵌入链接对象拉取短链载荷的行为，告警文档进程篡改终端防护配置。

## 5. 权威一手信源
- [The Gorgon Group: Slithering Between Nation State and Cybercrime - Unit 42](https://unit42.paloaltonetworks.com/unit42-gorgon-group-slithering-nation-state-cybercrime/)
