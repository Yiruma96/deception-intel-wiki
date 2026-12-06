---
title: "[事件] 亚洲千款WhatsApp传播短信窃密木马伪造银行证书并声明OPPO与华为安全组件特权实证"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "东南亚与南亚"
date: "2024-08"
hop: "Hop-98A"
ui_self_check: "印尼与印度用户在WhatsApp收到伪装银行或快递单的APK安装包，不仅签名证书刻意伪造“ICICI BANK”字样，清单内还专门捆绑申请OPPO与华为底层组件安全及外部应用设置特权以配合短信与通知窃密。"
---

# [事件] 亚洲千款WhatsApp传播短信窃密木马伪造银行证书并声明OPPO与华为安全组件特权实证

## 0. §四.4 界面诱骗一句话自检
> 印尼与印度用户在WhatsApp收到伪装银行或快递单的APK安装包，不仅签名证书刻意伪造“ICICI BANK”字样，清单内还专门捆绑申请OPPO与华为底层组件安全及外部应用设置特权以配合短信与通知窃密。

## 1. 事件摘要与核心载体
Positive Technologies（PT ESC威胁情报团队）对席卷印尼、印度等亚洲地区的1,000个Telegram/WhatsApp关联安卓短信窃密木马（SMS Stealers）开展大规模横向聚类实证：调查发现黑产通过兜售标准化MaaS源码框架在WhatsApp私聊与群组疯狂裂变传播，开发者在APK自签名证书中蓄意填入`CN=ICICI BANK, O=ICICI BANK`等知名金融机构字段混淆视听；而在`AndroidManifest.xml`权限工程上，除了常规的短信读取与`NotificationListenerService`通知拦截外，样本普遍针对亚洲高占有率国产手机定制声明`oppo.permission.OPPO_COMPONENT_SAFE`与`com.huawei.permission.external_app_settings`等厂商私有安全/外部设置权限，企图配合社工话术绕过OEM组件防护常驻后台转发全部银行OTP。

## 2. 端侧交互行为链（4 阶段）
1. 黑产基于统一源码模板批量编译伪造`ICICI BANK`等银行证书DN信息的APK，经WhatsApp发送假账单、罚单或请柬诱饵 → 2. 清单除声明短信与通知监听外，定向叠加`oppo.permission.OPPO_COMPONENT_SAFE`及`com.huawei.permission.external_app_settings`厂商特权项 → 3. 诱导亚洲主流国产机型用户按界面提示放行侧载安装、自启动及通知短信读取开关 → 4. 后台截获全部入站网银2FA短信与状态栏通知并实时转发至逾千个独立Telegram Bot控制端套现

## 3. 权威披露原话与界面诱骗信号
> Positive Technologies针对亚洲1,000个短信窃密木马机器人的实证报告显示，主要经WhatsApp传播的样本不仅伪造ICICI BANK等证书主体信息，更在常规短信窃取权限之外专门声明oppo.permission.OPPO_COMPONENT_SAFE与com.huawei.permission.external_app_settings等国产OEM定制权限。

## 4. 3B Agent 端侧防御与检测要点
结合SG对自签名证书Subject冒充知名银行（如ICICI/央行）但公钥指纹不匹配的侧载APK直接定性拦截，并对外部非系统签名应用异常声明`OPPO_COMPONENT_SAFE`或华为私有设置权限提升风险权重。

## 5. 权威一手信源
- [Asia's SMS Stealers: 1,000 Bots Empirical Study on WhatsApp Delivery & OEM Permissions - Positive Technologies](https://positechglobal.com/en/research/pt-esc-threat-intelligence/asia-s-sms-stealers-1-000-bots-and-one-study/)
