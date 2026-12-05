---
title: "[事件] Chrome网页乱码弹窗提示缺少HoeflerText字体包诱导下载运行木马"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-51B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/经典网页浮层"
date: "2024-01"
ui_self_check: "受害者在被篡改的网页乱码界面，被 Chrome“缺少 HoeflerText 字体”弹窗诱导点击更新下载并运行假字体包木马。"
tags:
  - "Hop-51B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Chrome网页乱码弹窗提示缺少HoeflerText字体包诱导下载运行木马

## 0. §四.4 界面诱骗一句话自检
> 受害者在被篡改的网页乱码界面，被 Chrome“缺少 HoeflerText 字体”弹窗诱导点击更新下载并运行假字体包木马。

## 1. 事件摘要与核心载体
Unit 42 经典网页浮层诱骗案例（首见于 EITest）：被黑网站将页面字体替换为乱码并叠加高仿 Chrome "HoeflerText" 字体包缺失更新弹窗，诱导访客点击 Update 下载运行假字体安装包落地远控木马。

## 2. 端侧交互行为链（4 阶段）
1. 访客打开被篡改显示乱码的正常网页 → 2. 页面叠加高仿 Chrome “缺少 HoeflerText 字体”弹窗 → 3. 点击 Update 按钮下载假字体安装程序 → 4. 运行安装包在端侧落地 RAT 远控木马。

## 3. 权威披露原话与界面诱骗信号
> The attackers behind the EITest campaign have occasionally implemented a social engineering scheme using fake HoeflerText popups to distribute malware targeting users of Google's Chrome browser.

## 4. 3B Agent 端侧防御与检测要点
现代浏览器绝不会通过网页弹窗要求下载 `.exe` 安装包“更新字体”，端侧直接拦截此类高仿浏览器系统浮层。

## 5. 权威一手信源
- [Unit 42: EITest Fake HoeflerText Font Popups](https://unit42.paloaltonetworks.com/unit42-hoeflertext-popups-targeting-google-chrome-users-now-pushing-rat-malware/)
