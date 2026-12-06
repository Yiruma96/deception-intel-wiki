---
title: "[事件] Tria Stealer伪装婚礼电子请柬诱导开启通知监听劫持WhatsApp与邮箱验证码案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "马来西亚与文莱"
date: "2025-01"
hop: "Hop-96A"
ui_self_check: "受害者在WhatsApp收到熟人或陌生号码发来的“婚礼电子邀请函（Undangan Pernikahan）”APK文件，安装后按查看请柬提示批准通知访问与短信权限，随即个人WhatsApp与邮箱账号被盗并向亲友群发借钱信息。"
---

# [事件] Tria Stealer伪装婚礼电子请柬诱导开启通知监听劫持WhatsApp与邮箱验证码案

## 0. §四.4 界面诱骗一句话自检
> 受害者在WhatsApp收到熟人或陌生号码发来的“婚礼电子邀请函（Undangan Pernikahan）”APK文件，安装后按查看请柬提示批准通知访问与短信权限，随即个人WhatsApp与邮箱账号被盗并向亲友群发借钱信息。

## 1. 事件摘要与核心载体
Kaspersky GReAT（Securelist）与学术追踪披露主要席卷马来西亚和文莱（累计衍生逾10.7万个关联变种样本）的安卓窃密木马Tria Stealer：说印尼语的攻击团伙通过社交网络与私信发送伪装成“数字婚礼请柬”的APK安装包，利用亲友喜宴社交礼仪诱导受害者侧载打开；应用启动时以“加载邀请函详情及接收宴会提醒”为幌子诱导用户授予短信读取及系统NotificationListenerService通知使用权，从而无需Root或漏洞即实时截获短信OTP、WhatsApp及WhatsApp Business聊天预览与Gmail/Outlook邮件通知，通过Telegram Bot API回传后接管受害者社交账号向通讯录熟人实施二次借钱诈骗。

## 2. 端侧交互行为链（4 阶段）
1. 通过社交软件发送冠以“婚礼电子邀请函”文件名的APK，利用人情礼仪降低收件人防备诱导侧载 → 2. 打开请柬应用时弹窗要求授予短信通话权限，并跳转系统设置诱导开启NotificationListenerService通知监听 → 3. 在通知栏解密预览层实时截获WhatsApp/WhatsApp Business双因素登录码及Gmail/Outlook重置邮件内容 → 4. 经Telegram Bot回传凭据夺取受害者WhatsApp会话，冒充号主向通讯录亲友批量发起紧急转账请求

## 3. 权威披露原话与界面诱骗信号
> Kaspersky调查报告显示，Tria Stealer持续以电子婚礼请柬为诱饵诱骗东南亚安卓用户侧载安装并开启通知监听与短信权限，静默劫持WhatsApp、WhatsApp Business及主流邮箱通知报文并经Telegram机器人回传以实施熟人冒充诈骗。

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger识别IM会话接收的“婚礼请柬/电子贺卡/快递单”类APK文件名话术，并由HSDR严禁静态展示类小工具注册NotificationListenerService监听加密即时通讯与邮件客户端通知流。

## 5. 权威一手信源
- [Tria Stealer Targets Android Users via Wedding Invitations for SMS & Notification Exfiltration - Securelist](https://securelist.com/tria-stealer-collects-sms-data-from-android-devices/115295/)
- [Empirical Scale of NotificationListenerService Weaponization in Tria Stealer - arXiv](https://arxiv.org/pdf/2603.02539)
