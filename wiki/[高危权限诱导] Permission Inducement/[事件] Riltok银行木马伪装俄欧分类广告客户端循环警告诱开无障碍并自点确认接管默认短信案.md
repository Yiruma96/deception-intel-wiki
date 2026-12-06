---
title: "[事件] Riltok银行木马伪装俄欧分类广告客户端循环警告诱开无障碍并自点确认接管默认短信案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "俄罗斯与欧洲"
date: "2019-06"
hop: "Hop-85B"
ui_self_check: "受害者侧载仿冒Avito与Youla二手交易应用后遭遇死循环伪造系统警告弹窗，被迫开启无障碍服务后木马自动点击是按钮将自身设为默认短信应用。"
---

# [事件] Riltok银行木马伪装俄欧分类广告客户端循环警告诱开无障碍并自点确认接管默认短信案

## 0. §四.4 界面诱骗一句话自检
> 受害者侧载仿冒Avito与Youla二手交易应用后遭遇死循环伪造系统警告弹窗，被迫开启无障碍服务后木马自动点击是按钮将自身设为默认短信应用。

## 1. 事件摘要与核心载体
Riltok（Real Token）移动银行木马借二手交易钓鱼短信伪装成Avito、Youla、Gumtree与Leboncoin客户端，启动后死循环弹出伪造系统安全警告逼迫用户开启AccessibilityService，获权瞬间自动在系统“更改短信应用（ROLE_SMS）”弹窗上模拟点击“Yes”接管默认短信角色并隐藏图标，随后叠加高仿银行卡核验覆盖层盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 二手商品询问短信发送短链引导卖家在仿冒Avito与Leboncoin网页侧载应用包 → 2. 应用启动后死循环弹出伪造系统警告逼迫用户在设置中开启无障碍服务 → 3. 利用无障碍服务自动点击系统默认短信切换框的确认按钮自授ROLE_SMS并隐藏图标 → 4. 监控前台金融与交易应用弹出收款银行卡全要素核验覆盖层并静默拦截银行验证短信

## 3. 权威披露原话与界面诱骗信号
> During installation, Riltok asks the user for permission to use special features in AccessibilityService by displaying a fake warning. After obtaining the desired rights, the Trojan sets itself as the default SMS app by independently clicking Yes in AccessibilityService, before vanishing from the device screen.

## 4. 3B Agent 端侧防御与检测要点
在系统RoleManager默认短信与电话切换弹窗激活期间，结合SG + HSDR强制屏蔽来自第三方AccessibilityService的自动化点击事件。

## 5. 权威一手信源
- [Riltok mobile Trojan: A banker with global reach](https://securelist.com/mobile-banker-riltok/91374/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Riltok_GoogleServisesTypoLoop_bbc268ca|[sample] Android_Riltok_GoogleServisesTypoLoop_bbc268ca（Riltok仿Play Market木马：拼写混淆Google Servises+1500ms循环假Google Play崩溃窗）]]（`sha256:bbc268ca63ee` · 本地APK与审计目录已落盘）
