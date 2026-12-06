---
title: "[事件] ESET实网追踪TZRat罗马尼亚与阿联酋行动：高仿Chrome加载页诱开无障碍后切Coindisco掩护并投射假低电量与黑屏遮罩录屏案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "罗马尼亚与阿联酋"
date: "2026-12"
hop: "Hop-110A"
ui_self_check: "侧载应用启动后伪装Google Chrome加载页诱导开启无障碍服务，授权完成立即跳转展示英文版Coindisco加密货币买卖页作障眼法，同时在后台弹出假系统更新、低电量警告或纯黑遮罩实时录屏操控手机。"
---

# [事件] ESET实网追踪TZRat罗马尼亚与阿联酋行动：高仿Chrome加载页诱开无障碍后切Coindisco掩护并投射假低电量与黑屏遮罩录屏案

## 0. §四.4 界面诱骗一句话自检
> 侧载应用启动后伪装Google Chrome加载页诱导开启无障碍服务，授权完成立即跳转展示英文版Coindisco加密货币买卖页作障眼法，同时在后台弹出假系统更新、低电量警告或纯黑遮罩实时录屏操控手机。

## 1. 事件摘要与核心载体
ESET 研究员 Lukáš Štefanko 于 2026 年 12 月初披露针对罗马尼亚与阿联酋安卓用户的活跃远控木马 `TZRat`（代码与后台管理面板包含中文字符串）的实网端侧伪装与遮罩细节。该木马经短信钓鱼或恶意广告引导商店外侧载安装，首屏高仿 `Google Chrome` 浏览器加载动画以降低戒心并催促授予无障碍服务权限；一旦受害者放行，其初始化流程立即切出英文版加密货币出入金聚合平台 `Coindisco` 界面作为业务障眼法稳住用户，暗中却启动实时屏幕推流、键盘记录与数据外传，并在操作员远程干预手机银行或系统设置时，按需投射**伪装系统更新进度、虚假低电量告警（Low Battery Warning）或纯黑屏覆盖层**严密遮挡后台真实点击轨迹。

## 2. 端侧交互行为链（4 阶段）
1. **L0 短信与广告侧载假Chrome加载入口**：在罗马尼亚与阿联酋定向诱导下载非商店 APK，启动渲染逼真的 `Google Chrome` 加载界面。
2. **L1 浏览器组件升级话术诱导无障碍**：以完成浏览器加载初始化为由诱骗用户在系统设置中授予 `AccessibilityService` 权限。
3. **L2 授权即跳Coindisco聚合页实施业务伪装**：拿到无障碍权限后立即加载英文版 `Coindisco` 加密资产买卖界面，消除受害者对空壳应用的怀疑。
4. **L4 三态伪装遮罩掩护后台录屏与代操作**：启动屏幕推流与按键记录，远程操作敏感应用时叠加“假更新”“低电量警告”或纯黑全屏遮罩隐藏屏幕上的自动点击。

## 3. 权威披露原话与界面诱骗信号
> ESET 一线取证揭示，TZRat 不仅用假 Chrome 加载动画铺垫无障碍诱导、借 Coindisco 页面作授权后障眼法，还配备了假更新、假低电量警告与纯黑屏三种情景覆盖层掩护后台实时录屏与远程操作。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：检测非官方签名的 Chrome 加载资源包内嵌多套本地全屏状态遮罩（假更新/低电量/纯黑图）及中文管理端通信协议。
- **page-tagger（页面打标）**：精准识别侧载应用在获得无障碍权限瞬间覆盖全屏的“电量严重不足即将关机”或“系统更新中请勿触碰”伪系统遮罩，核验真实系统 `BatteryManager` 电量与界面文案的矛盾。
- **HSDR + 3B Agent**：当系统真实电量高于 `20%` 却有第三方应用绘制“低电量关机”全屏浮窗且同时存在无障碍点击事件注入时，立即强制撤窗并终止目标服务。

## 5. 权威一手信源
- [New TZRat Android Malware Silently Hijacks Phones with Fake Chrome Screen, Coindisco Decoy & Low-Battery/Black-Screen Overlays - The Hacker News](https://thehackernews.com/2026/12/new-tzrat-android-malware-silently.html)
