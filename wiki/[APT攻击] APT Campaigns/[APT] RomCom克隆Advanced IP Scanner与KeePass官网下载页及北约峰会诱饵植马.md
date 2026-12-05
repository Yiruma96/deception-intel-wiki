---
title: "[APT] RomCom克隆Advanced IP Scanner与KeePass官网下载页及北约峰会诱饵植马"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-56A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "乌克兰及北约成员国政军防务"
date: "2023-07"
ui_self_check: "受害者在近似拼写域名承载的高仿Advanced IP Scanner、KeePass官网下载界面及北约峰会议程文档界面，被下载按钮与诱饵文档诱导手动下载运行捆绑RomCom后门的安装包。"
tags:
  - "Hop-56A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] RomCom克隆Advanced IP Scanner与KeePass官网下载页及北约峰会诱饵植马

## 0. §四.4 界面诱骗一句话自检
> 受害者在近似拼写域名承载的高仿Advanced IP Scanner、KeePass官网下载界面及北约峰会议程文档界面，被下载按钮与诱饵文档诱导手动下载运行捆绑RomCom后门的安装包。

## 1. 事件摘要与核心载体
微软威胁情报披露 Storm-0978（RomCom / Tropical Scorpius）双线界面诱骗行动：一方面注册高度近似拼写域名（如 `advanced-ip-scaner[.]com`）1:1 克隆 IT 网管与密码管理软件官网诱导下载木马化安装器（前台正常装真软件）；另一方面投递伪装北约峰会议题与假 OneDrive 页面诱使防务人员点击中招。

## 2. 端侧交互行为链（4 阶段）
1. 注册近似拼写域名像素级克隆 Advanced IP Scanner 与 KeePass 等工具官网 → 2. 结合搜索广告导流或投递国际防务峰会议题鱼叉邮件指向伪造下载页 → 3. 目标在高仿界面点击下载并运行木马化安装器或打开诱饵文档 → 4. 前台正常启动合法软件消除戒心，后台静默驻留 RomCom 远控后门。

## 3. 权威披露原话与界面诱骗信号
> To host the trojanized installers for delivery, Storm-0978 typically registers malicious domains mimicking the legitimate software (for example, advanced-ip-scaner[.]com).

## 4. 3B Agent 端侧防御与检测要点
政务与防务机构严禁从搜索引擎直接下载开源运维与密码软件，端侧核验安装包签名与源站域名拼写距离，拦截双生捆绑释放行为。

## 5. 权威一手信源
- [Microsoft Security Blog: Storm-0978 RomCom Espionage & Trojanized Installers](https://www.microsoft.com/en-us/security/blog/2023/07/11/storm-0978-attacks-reveal-financial-and-espionage-motives/)
