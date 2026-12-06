---
title: "[APT] SnatchCrypto投递伪装求职沟通资料的木马化应用捆绑包诱导区块链员工运行远控案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "日本与全球"
date: "2023-05"
hop: "Hop-84B"
ui_self_check: "受害者在职场社交平台私信或邮件附件解压后的访达界面中，被查看高薪岗位职责或团队协作沟通文档的话术诱导双击打开伪装成资料的木马化应用捆绑包。"
---

# [APT] SnatchCrypto投递伪装求职沟通资料的木马化应用捆绑包诱导区块链员工运行远控案

## 0. §四.4 界面诱骗一句话自检
> 受害者在职场社交平台私信或邮件附件解压后的访达界面中，被查看高薪岗位职责或团队协作沟通文档的话术诱导双击打开伪装成资料的木马化应用捆绑包。

## 1. 事件摘要与核心载体
DangerousPassword组织向区块链企业投递伪装招聘或沟通资料的木马化应用包，诱导员工双击打开诱饵界面，后台静默执行脚本拉取并解密远控载荷。

## 2. 端侧交互行为链（4 阶段）
1. 盗用职场社交账号伪装招聘方接触加密货币交易所员工与开发者 → 2. 投递伪装成职位说明或业务沟通资料的木马化应用捆绑包 → 3. 诱导目标双击运行展示诱饵窗口并同步在后台调用脚本拉取外部程序 → 4. 异或解密载荷并建立高频信标回连通道实施主机信息采集与远控

## 3. 权威披露原话与界面诱骗信号
> In addition, we have confirmed that the LinkedIn accounts that contact the target send malware disguising themselves as those who offer jobs.

## 4. 3B Agent 端侧防御与检测要点
识别应用捆绑包内脚本解释器发起的外部载荷拉取行为，结合终端启动项与周期性信标通信检测定向远控驻留。

## 5. 权威一手信源
- [Attack Trends Related to DangerousPassword - JPCERT/CC Eyes](https://blogs.jpcert.or.jp/en/2023/05/dangerouspassword.html)
- [DangerousPassword attacks targeting developers' Windows, macOS, and Linux environments - JPCERT/CC](https://blogs.jpcert.or.jp/en/2023/07/dangerouspassword_dev.html)
