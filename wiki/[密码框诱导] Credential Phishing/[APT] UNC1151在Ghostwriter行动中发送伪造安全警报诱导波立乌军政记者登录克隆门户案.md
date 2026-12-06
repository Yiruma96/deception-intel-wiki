---
title: "[APT] UNC1151在Ghostwriter行动中发送伪造安全警报诱导波立乌军政记者登录克隆门户案"
schema_version: "2.3"
entry_type: "APT"
category: "[密码框诱导] Credential Phishing"
region: "波兰 / 立陶宛 / 拉脱维亚 / 乌克兰"
date: "2021-11"
hop: "Hop-72B"
ui_self_check: "波兰、立陶宛与乌克兰军政官员及媒体记者在打开伪装成账户异常安全通知的邮件链接后，在高度仿冒政府网页邮箱或社交媒体登录框界面中输入个人账号与密码。"
---

# [APT] UNC1151在Ghostwriter行动中发送伪造安全警报诱导波立乌军政记者登录克隆门户案

## 0. §四.4 界面诱骗一句话自检
> 波兰、立陶宛与乌克兰军政官员及媒体记者在打开伪装成账户异常安全通知的邮件链接后，在高度仿冒政府网页邮箱或社交媒体登录框界面中输入个人账号与密码。

## 1. 事件摘要与核心载体
Mandiant披露白俄罗斯关联组织UNC1151支撑Ghostwriter信息战与间谍行动，向东欧及波罗的海国家军政人员与记者发送账户安全核验钓鱼信，诱导在高仿政府Webmail及社媒登录框提交凭据以接管账号篡改门户。

## 2. 端侧交互行为链（4 阶段）
1. 向东欧军政官员与媒体记者发送伪造账户异常登录或安全核验告警邮件 → 2. 诱导受害者点击核验链接跳转至仿冒政府网页邮箱或社交平台页面 → 3. 终端浏览器呈现像素级克隆登录表单诱导输入账号密码重验身份 → 4. 实时回传窃取的登录凭据用于长期窃密及劫持政媒账号发布虚假信息

## 3. 权威披露原话与界面诱骗信号
> UNC1151 uses credential harvesting domains attempting to spoof legitimate webmail providers, generic login pages, and the legitimate websites of their targets.

## 4. 3B Agent 端侧防御与检测要点
高敏感政媒机构邮箱应强制绑定WebAuthn物理安全密钥，端侧浏览器基于视觉指纹与证书主体交叉比对阻断克隆Webmail表单提交。

## 5. 权威一手信源
- [UNC1151 Assessed with High Confidence to have Links to Belarus (Ghostwriter) | Google Cloud Mandiant](https://cloud.google.com/blog/topics/threat-intelligence/unc1151-linked-to-belarus-government)
