---
title: "[事件] Ztorg短信扣费分支潜伏Google Play魔术浏览器与分贝仪诱导短信权限静默发送高额增值短信案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2017-06"
hop: "Hop-89B"
ui_self_check: "受害者从Google Play安装超五万次下载的Magic Browser浏览器或Noise Detector分贝检测工具并同意短信权限后，手机在无感知状态下向高额收费特服号发送定制短信并自动删回执。"
---

# [事件] Ztorg短信扣费分支潜伏Google Play魔术浏览器与分贝仪诱导短信权限静默发送高额增值短信案

## 0. §四.4 界面诱骗一句话自检
> 受害者从Google Play安装超五万次下载的Magic Browser浏览器或Noise Detector分贝检测工具并同意短信权限后，手机在无感知状态下向高额收费特服号发送定制短信并自动删回执。

## 1. 事件摘要与核心载体
卡巴斯基披露Ztorg家族弃用高噪音Root模块转型为隐蔽短信扣费木马，通过伪装成Magic Browser与Noise Detector两款实用工具绕过审查上架Google Play（合计逾6万次安装）；用户在正常使用网页浏览或环境噪音测量界面时被诱导批准短信收发权限，木马随即连接C2获取目标国家高额增值短号静默发送付费订阅短信，并立即拦截删除运营商下发的扣费提醒短信。

## 2. 端侧交互行为链（4 阶段）
1. 伪装成Magic Browser轻量浏览器与分贝噪音检测工具上架Google Play官方商店 → 2. 用户打开正常工具界面时弹出运行时权限框诱导批准发送与管理短信权限 → 3. 上传SIM卡运营商代码从远端获取匹配的付费增值服务短号静默外发订阅短信 → 4. 实时拦截并静默删除入站扣费确认短信与账单提醒防止受害者察觉话费流失

## 3. 权威披露原话与界面诱骗信号
> Distributed on Google Play through Magic Browser and Noise Detector with over 60,000 combined installs, the Ztorg Trojan-SMS requests SMS permissions to silently send premium-rate SMS messages and delete incoming confirmation messages.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR拦截浏览器与传感器测量工具无合理业务触发SEND_SMS向短号码发送计费指令及篡改删除短信收件箱记录的行为。

## 5. 权威一手信源
- [Ztorg on Google Play: From Rooting to Silent Premium SMS Trojan](https://securelist.com/ztorg-from-rooting-to-sms/78775/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Ztorg_TripleCAccessibilityOverlay_364a50a2|[sample] Android_Ztorg_TripleCAccessibilityOverlay_364a50a2（Ztorg货币转换器外壳：三连c拼写混淆Acccessibility+亮屏充电广播强弹全屏透明遮罩）]]（`sha256:364a50a23c2b` · 本地APK与审计目录已落盘）
