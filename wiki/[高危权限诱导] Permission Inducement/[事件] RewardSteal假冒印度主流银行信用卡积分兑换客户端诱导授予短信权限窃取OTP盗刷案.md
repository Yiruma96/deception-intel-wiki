---
title: "[事件] RewardSteal假冒印度主流银行信用卡积分兑换客户端诱导授予短信权限窃取OTP盗刷案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "印度"
date: "2023-11"
hop: "Hop-89A"
ui_self_check: "印度储户在WhatsApp收到银行积分即将清零兑换现金通知侧载仿冒官方银行应用，批准短信接收读取权限并在高仿兑换表单填入卡号PIN码后短信OTP被实时转发盗刷。"
---

# [事件] RewardSteal假冒印度主流银行信用卡积分兑换客户端诱导授予短信权限窃取OTP盗刷案

## 0. §四.4 界面诱骗一句话自检
> 印度储户在WhatsApp收到银行积分即将清零兑换现金通知侧载仿冒官方银行应用，批准短信接收读取权限并在高仿兑换表单填入卡号PIN码后短信OTP被实时转发盗刷。

## 1. 事件摘要与核心载体
微软威胁情报披露针对印度储户的大规模移动银行社工战役（Trojan:AndroidOS/RewardSteal与SpyBanker）：诈骗团伙冒充印度各大商业银行在WhatsApp与Telegram推送“高额信用卡奖励积分逾期作废、立即下载官方App兑现”链接，诱导储户侧载伪装网银安装包并在首屏批准短信拦截权限，随后在应用内渲染逼真积分兑现表单一次性套取卡号、网银密码并静默转发一次性OTP短信。

## 2. 端侧交互行为链（4 阶段）
1. 在WhatsApp发送冒充印度主流商业银行的信用卡积分清零兑现通知与恶意下载链接 → 2. 诱导储户开启未知来源侧载顶着官方银行徽标与名称的RewardSteal安装包 → 3. 首次打开弹出系统权限框诱导批准读取与转发短信权限以获取所谓积分核验码 → 4. 界面展示高仿积分兑现申请表骗取卡号与PIN码同时后台将银行交易OTP短信秒转C2

## 3. 权威披露原话与界面诱骗信号
> Mobile banking trojan campaigns such as Trojan:AndroidOS/RewardSteal target users in India on WhatsApp by impersonating legitimate banks offering reward points redemption, luring victims to grant SMS permissions and enter card credentials to steal OTPs.

## 4. 3B Agent 端侧防御与检测要点
利用page-tagger识别仿冒商业银行积分兑现的侧载应用表单，并由SG + HSDR拦截非官方签名金融包注册SMS_RECEIVED广播将银行验证码外发至陌生号码或C2接口。

## 5. 权威一手信源
- [Social engineering attacks lure Indian users to install RewardSteal Android banking trojans](https://www.microsoft.com/en-us/security/blog/2023/11/20/social-engineering-attacks-lure-indian-users-to-install-android-banking-trojans/)
