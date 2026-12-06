---
title: "[APT] Silence金融黑客集团利用同行失陷邮箱投递伪装开户与银行结算请求的帮助文档入侵银行内网案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "东欧、独联体与亚太银行业"
date: "2017-11"
hop: "Hop-76B"
ui_self_check: "商业银行职员在收到来自真实同行机构邮箱的开户或跨行清算请求邮件后，双击打开伪装成业务说明的编译帮助附件并浏览页面文字时，后台静默执行内嵌载荷令银行终端被接管。"
---

# [APT] Silence金融黑客集团利用同行失陷邮箱投递伪装开户与银行结算请求的帮助文档入侵银行内网案

## 0. §四.4 界面诱骗一句话自检
> 商业银行职员在收到来自真实同行机构邮箱的开户或跨行清算请求邮件后，双击打开伪装成业务说明的编译帮助附件并浏览页面文字时，后台静默执行内嵌载荷令银行终端被接管。

## 1. 事件摘要与核心载体
卡巴斯基与Group-IB披露专门猎杀金融机构的有组织犯罪团伙，其利用已失陷银行员工的真实企业邮箱向其他银行发送开户与清算合作邮件，诱导行员双击编译帮助文档诱饵，进而在内网驻留屏幕录制模块摸清银行操作流程盗取巨款。

## 2. 端侧交互行为链（4 阶段）
1. 操控已失陷金融机构真实员工邮箱向目标银行发送日常开户或对账邮件 → 2. 诱导银行柜员或后台人员双击打开伪装业务附件的编译帮助文件 → 3. 窗口展示正常金融业务文本同时静默拉起下载器植入远控套件 → 4. 长期录制操作员桌面屏幕学习支付系统流程后操控自助取款机或卡清算系统吐钞

## 3. 权威披露原话与界面诱骗信号
> The cybercriminals using Silence send spear-phishing emails as initial infection vectors, often using the addresses of employees of an already infected financial institution

## 4. 3B Agent 端侧防御与检测要点
金融机构终端安全智能体应禁止邮件客户端直接调用系统帮助阅读器执行编译帮助附件，并对异常桌面录屏驻留行为告警。

## 5. 权威一手信源
- [Silence – a new Trojan attacking financial organizations - Kaspersky Securelist](https://securelist.com/the-silence/83009/)
- [Silence: Moving into the darkside of financial institutions - Group-IB](https://www.group-ib.com/media-center/press-releases/silence/)
