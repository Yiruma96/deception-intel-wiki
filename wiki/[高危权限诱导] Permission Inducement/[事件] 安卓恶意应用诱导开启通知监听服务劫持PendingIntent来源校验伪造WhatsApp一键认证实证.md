---
title: "[事件] 安卓恶意应用诱导开启通知监听服务劫持PendingIntent来源校验伪造WhatsApp一键认证实证"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-03"
hop: "Hop-89A"
ui_self_check: "受害者在系统设置中手动批准某款第三方工具的通知使用权（NotificationListenerService）后，该应用无需Root即可从通知栏截获PendingIntent对象伪造合法合作应用身份完成WhatsApp一键认证。"
---

# [事件] 安卓恶意应用诱导开启通知监听服务劫持PendingIntent来源校验伪造WhatsApp一键认证实证

## 0. §四.4 界面诱骗一句话自检
> 受害者在系统设置中手动批准某款第三方工具的通知使用权（NotificationListenerService）后，该应用无需Root即可从通知栏截获PendingIntent对象伪造合法合作应用身份完成WhatsApp一键认证。

## 1. 事件摘要与核心载体
学术与安全团队披露针对Android第三方SDK身份认证机制的PendingIntent来源混淆攻击：攻击者仅需诱导用户在设置弹窗中手动开启恶意应用的NotificationListenerService通知访问权限（无需Root或系统漏洞），即可在后台回调中完整提取其他正版应用通知携带的PendingIntent句柄，利用getCreatorPackage校验缺陷冒充受信任合作伙伴应用发起WhatsApp一键登录与支付操作。

## 2. 端侧交互行为链（4 阶段）
1. 伪装实用工具应用在端侧弹出引导提示诱骗用户在系统设置勾选授予通知使用权 → 2. 注册NotificationListenerService接收全机所有应用发布的状态栏通知回调事件 → 3. 从目标社交与支付通知中提取携带原始创建者包名身份的PendingIntent对象 → 4. 重放触发PendingIntent绕过SDK服务端getCreatorPackage白名单校验劫持一键身份认证

## 3. 权威披露原话与界面诱骗信号
> Once an attacker obtains NotificationListenerService access via user opt-in in Settings without root or exploits, the app receives full access to notifications' PendingIntent objects to spoof partner app identity via getCreatorPackage() in flows such as WhatsApp one-tap authentication.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR严控非穿戴通知助手类应用申请NotificationListenerService，并在SDK跨进程鉴权层弃用getCreatorPackage改用绑定签名挑战响应校验。

## 5. 权威一手信源
- [Exploiting PendingIntent Provenance Confusion via NotificationListenerService to Spoof Android SDK Authentication](https://arxiv.org/pdf/2603.02539)
