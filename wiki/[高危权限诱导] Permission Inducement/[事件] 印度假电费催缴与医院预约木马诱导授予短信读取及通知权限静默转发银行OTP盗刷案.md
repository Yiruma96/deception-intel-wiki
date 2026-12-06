---
title: "[事件] 印度假电费催缴与医院预约木马诱导授予短信读取及通知权限静默转发银行OTP盗刷案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "印度"
date: "2024-03"
hop: "Hop-81B"
ui_self_check: "受害者在假冒电力公司缴费应用的系统权限弹窗界面上，被当晚停电断供需立即在线核验账单的恐慌话术诱导，点击允许按钮授予了短信收发读取权限。"
---

# [事件] 印度假电费催缴与医院预约木马诱导授予短信读取及通知权限静默转发银行OTP盗刷案

## 0. §四.4 界面诱骗一句话自检
> 受害者在假冒电力公司缴费应用的系统权限弹窗界面上，被当晚停电断供需立即在线核验账单的恐慌话术诱导，点击允许按钮授予了短信收发读取权限。

## 1. 事件摘要与核心载体
McAfee披露印度假冒电费催缴与挂号服务的恶意软件即服务活动，欺骗受害者侧载伪装安装包并在首屏点击允许授予短信与通知读取权限，静默转发银行验证码盗刷存款。

## 2. 端侧交互行为链（4 阶段）
1. 诈骗团伙群发断电告警通知诱骗印度用户访问高仿电力局网页下载假冒电费缴纳安装包 → 2. 受害者启动应用准备补缴小额账单时首屏立即弹出系统短信查看与发送权限请求确认框 → 3. 受害者点击允许后应用加载内嵌钓鱼表单骗取银行卡及个人身份凭证同时启动后台监听服务 → 4. 木马实时截获银行下发的一次性交易验证码并静默转发至受控中继号码完成卢比存款盗刷

## 3. 权威披露原话与界面诱骗信号
> If victims click the “Allow” button, the malware starts a background service that secretly monitors users' text messages and forwards them to a number which is from C2 server.

## 4. 3B Agent 端侧防御与检测要点
识别民生缴费类侧载应用启动即索取短信与通知读取权限的诱导弹窗，阻断后台向陌生号码静默转发银行验证码。

## 5. 权威一手信源
- [Android Phishing Scam Using Malware-as-a-Service on the Rise in India | McAfee Blog](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/android-phishing-scam-using-malware-as-a-service-on-the-rise-in-india/)
