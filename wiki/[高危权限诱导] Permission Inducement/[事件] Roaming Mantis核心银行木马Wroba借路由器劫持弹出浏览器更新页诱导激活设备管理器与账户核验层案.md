---
title: "[事件] Roaming Mantis核心银行木马Wroba借路由器劫持弹出浏览器更新页诱导激活设备管理器与账户核验层案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "韩国与日本及全球二十七语种"
date: "2018-05"
hop: "Hop-83A"
ui_self_check: "受害者在连接被劫持路由器访问网页时被伪造Chrome浏览器版本过期提示诱导下载运行更新包，并在启动后被账户存在风险需认证的全屏悬浮弹窗诱导授予设备管理器权限与谷歌银行凭据。"
---

# [事件] Roaming Mantis核心银行木马Wroba借路由器劫持弹出浏览器更新页诱导激活设备管理器与账户核验层案

## 0. §四.4 界面诱骗一句话自检
> 受害者在连接被劫持路由器访问网页时被伪造Chrome浏览器版本过期提示诱导下载运行更新包，并在启动后被账户存在风险需认证的全屏悬浮弹窗诱导授予设备管理器权限与谷歌银行凭据。

## 1. 事件摘要与核心载体
Roaming Mantis团伙篡改路由器解析推送二十七语种假Chrome更新页投放Wroba木马，诱导激活设备管理器特权并叠加账户风险核验全屏覆盖层窃取金融凭据。

## 2. 端侧交互行为链（4 阶段）
1. 劫持公共或家用路由器域名解析将移动浏览器重定向至伪造Chrome更新落地页 → 2. 诱导下载安装木马化浏览器更新包并在首屏请求激活BIND_DEVICE_ADMIN设备管理器 → 3. 启动本地微型网页服务并在所有窗口顶层叠加账户存在风险需认证的全屏覆盖层 → 4. 实时检测韩国等地区主流网银包名并诱导录入双因素凭据与身份信息

## 3. 权威披露原话与界面诱骗信号
> For instance, after installation, the malware overlays all other windows with one carrying a message in broken English: “Account No. exists risks, use after certification”.

## 4. 3B Agent 端侧防御与检测要点
拦截网页伪造浏览器升级触发的侧载安装包，并阻断具备设备管理器特权的未知应用启动本地环回网页服务绘制全屏钓鱼覆盖层。

## 5. 权威一手信源
- [Roaming Mantis uses DNS hijacking to infect Android smartphones - Kaspersky Securelist](https://securelist.com/roaming-mantis-uses-dns-hijacking-to-infect-android-smartphones/85178/)
- [Roaming Mantis dabbles in mining and phishing multilingually - Kaspersky Securelist](https://securelist.com/roaming-mantis-dabbles-in-mining-and-phishing-multilingually/85607/)
