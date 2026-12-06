---
title: "[事件] MoqHao与Roaming Mantis劫持路由器DNS跳高仿日韩安全警察应用诱授短信权限借推送通道窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "日本与韩国"
date: "2019-08"
hop: "Hop-91A"
ui_self_check: "日韩手机用户连接被篡改DNS的Wi-Fi打开网页时弹出安全告警页引导跳转Google Play或落地页安装伪装警方或安全防护应用，批准短信与电话状态权限后通过第三方推送通道持续外泄全部短信。"
---

# [事件] MoqHao与Roaming Mantis劫持路由器DNS跳高仿日韩安全警察应用诱授短信权限借推送通道窃密案

## 0. §四.4 界面诱骗一句话自检
> 日韩手机用户连接被篡改DNS的Wi-Fi打开网页时弹出安全告警页引导跳转Google Play或落地页安装伪装警方或安全防护应用，批准短信与电话状态权限后通过第三方推送通道持续外泄全部短信。

## 1. 事件摘要与核心载体
McAfee移动研究团队披露Roaming Mantis（MoqHao / XLoader）针对日韩用户的演进战役：攻击者入侵弱口令家用路由器篡改DNS解析，在移动端弹出日韩双语安全防护警告页，诱骗受害者下载上架Google Play的精简伪装安全工具（如com.jptest.tools2019）及假冒韩国警方应用；应用诱导用户授予读取手机状态与SMS/MMS短信权限后，巧妙借用合法第三方推送通知服务（Push Notification Service）下发C2控制指令静默回传本机号码与验证码短信。

## 2. 端侧交互行为链（4 阶段）
1. 篡改路由器DNS将移动浏览器请求劫持至伪造系统风险告警页引导安装日韩安全防护或警方应用 → 2. 以精简代码绕过Google Play初审上架并在用户启动时诱导批准读取IMEI号码与短信收发权限 → 3. 复用合法云推送通知服务（Push Notification Service）通道隐藏C2指令流量逃避域名封禁 → 4. 接收云推送唤醒指令静默搜集受害者完整SIM卡手机号与双向短信内容回传远端团伙

## 3. 权威披露原话与界面诱骗信号
> Related to the MoqHao (XLoader / Roaming Mantis) DNS hijacking phishing campaign, fake Japanese security and Korean police apps distributed on Google Play trick users into granting device and SMS/MMS permissions while receiving C2 commands via a Push Notification Service.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR检测无官方机构背书的“安全/警方”应用申请READ_SMS权限并通过商业推送SDK透传加密远控指令的隐蔽信道行为。

## 5. 权威一手信源
- [MoqHao Related Android Spyware Targeting Japan and Korea Found on Google Play - McAfee Labs](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/moqhao-related-android-spyware-targeting-japan-and-korea-found-on-google-play/)
- [Roaming Mantis Part III: DNS Hijacking and Multilingual Mobile Phishing - Securelist](https://securelist.com/roaming-mantis-part-3/88071/)
