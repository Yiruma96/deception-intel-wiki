---
title: "[事件] 伪装华为官方应用赢手机福利的安卓蠕虫诱导授予通知访问权限劫持WhatsApp自动回复案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2021-01"
hop: "Hop-81B"
ui_self_check: "受害者在系统通知访问权限授权界面中，被下载应用赢取免费智能手机的抽奖激活话术诱导，为伪装华为移动客户端的恶意程序开启了通知读取与快捷回复权限。"
---

# [事件] 伪装华为官方应用赢手机福利的安卓蠕虫诱导授予通知访问权限劫持WhatsApp自动回复案

## 0. §四.4 界面诱骗一句话自检
> 受害者在系统通知访问权限授权界面中，被下载应用赢取免费智能手机的抽奖激活话术诱导，为伪装华为移动客户端的恶意程序开启了通知读取与快捷回复权限。

## 1. 事件摘要与核心载体
ESET披露伪装华为移动应用抽奖福利的安卓蠕虫，通过仿冒商店页面诱导侧载安装后索取通知访问权限，利用通知快捷回复机制自动向WhatsApp联系人群发钓鱼链接。

## 2. 端侧交互行为链（4 阶段）
1. 受害者收到好友WhatsApp发来的下载应用赢取手机抽奖链接并跳转高仿Google Play网页侧载假冒Huawei应用 → 2. 应用启动后以完成抽奖登记及保持后台连接为由引导受害者在系统设置中开启通知访问权限 → 3. 蠕虫驻留后台持续监听收到的所有WhatsApp新消息状态栏通知并获取快捷回复动作句柄 → 4. 木马直接调用系统内联回复功能向发信联系人自动回传远端下发的欺诈与钓鱼诱导链接实现蠕虫扩散

## 3. 权威披露原话与界面诱骗信号
> automatically replying to any WhatsApp message notification with a link to a malicious fake Huawei Mobile app.

## 4. 3B Agent 端侧防御与检测要点
监测第三方应用获取通知访问权限后高频调用通知内联回复接口的异常行为，及时阻断即时通讯蠕虫式外发链接。

## 5. 权威一手信源
- [Wormable Android malware spreads via WhatsApp messages - ESET](https://www.eset.com/blog/en/home-topics/device-protection/wormable-android-malware-spreads-whatsapp-messages/)
- [ESET Threat Report T1 2021](https://web-assets.eset.com/fileadmin/ESET/CZ/Threat-report/eset_threat_report_t12021.pdf)
