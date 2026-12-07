---
title: "[事件] 波兰CERT Polska剖析BankBot变种混入Google Play官方商店借SmsReceiver静默截获全量银行OTP短信链"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "波兰与欧洲"
date: "2018-01"
hop: "Hop-135A"
ui_self_check: "CERT Polska追踪到至少3款伪装常规工具的BankBot变种成功绕过审查混入Google Play官方商店，落地后通过SmsReceiver广播接收器静默截获全部入站银行OTP短信并回传C2。"
---

# [事件] 波兰CERT Polska剖析BankBot变种混入Google Play官方商店借SmsReceiver静默截获全量银行OTP短信链

## 0. §四.4 界面诱骗一句话自检
> CERT Polska追踪到至少3款伪装常规工具的BankBot变种成功绕过审查混入Google Play官方商店，落地后通过SmsReceiver广播接收器静默截获全部入站银行OTP短信并回传C2。

## 1. 事件摘要与核心载体
波兰国家CERT（CERT Polska）发布《Analysis of a Polish BankBot》，记录面向波兰金融用户的Android银行木马BankBot变种渗透官方渠道的实战样本：攻击者将至少3款携带恶意代码的伪装应用成功上架至Google Play官方商店以消除普通用户对侧载的警惕；应用安装并诱获短信权限后，通过注册继承自BroadcastReceiver的SmsReceiver类（onReceive监听入站短信），在后台静默截获受害者手机收到的全部银行交易一次性验证码（OTP）并实时回传C2服务器，配合钓鱼界面完成资金盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者将至少3款伪装良性工具的BankBot变种成功上架至Google Play官方商店 → 2. 利用官方商店信任背书诱导波兰用户下载安装并授予基础短信/通知权限 → 3. 后台注册SmsReceiver广播接收器持续静默截获所有入站银行OTP短信 → 4. 将截获验证码实时转发至C2并配合银行覆盖层完成账户资金盗刷

## 3. 权威披露核心信号与界面诱骗机制
> CERT Polska证实至少3款BankBot银行木马变种成功混入Google Play官方商店，通过SmsReceiver广播接收器全量截获并外传银行OTP短信。

## 4. 3B Agent 端侧防御与检测要点
端侧SG与HSDR不应仅因来源为官方商店就豁免短信监听审计，需对非默认短信类应用注册高优先级SMS BroadcastReceiver并立即外联回传短信内容的行为实时阻断。

## 5. 权威一手信源
- [Analysis of a Polish BankBot - CERT Polska](https://cert.pl/en/posts/2018/01/analysis-of-a-polish-bankbot/)
