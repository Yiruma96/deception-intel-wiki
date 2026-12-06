---
title: "[事件] SimBad恶意广告SDK潜伏两百零六款Google Play模拟游戏隐藏图标并强制拉起浏览器跳转钓鱼页案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2019-03"
hop: "Hop-87B"
ui_self_check: "受害者从Google Play下载模拟驾驶等热门游戏（累计一点五亿次安装）后桌面游戏图标突然消失，解锁屏幕时频繁弹出全屏广告并自动打开浏览器跳转虚假钓鱼或侧载页。"
---

# [事件] SimBad恶意广告SDK潜伏两百零六款Google Play模拟游戏隐藏图标并强制拉起浏览器跳转钓鱼页案

## 0. §四.4 界面诱骗一句话自检
> 受害者从Google Play下载模拟驾驶等热门游戏（累计一点五亿次安装）后桌面游戏图标突然消失，解锁屏幕时频繁弹出全屏广告并自动打开浏览器跳转虚假钓鱼或侧载页。

## 1. 事件摘要与核心载体
Check Point披露潜伏在206款Google Play模拟经营与驾驶游戏中的恶意SDK战役SimBad（总下载量近1.5亿次）：开发者被诱骗集成伪装广告组件RXDrioder后，应用一旦安装即监听BOOT_COMPLETED与USER_PRESENT解锁广播，按C2指令移除桌面启动器图标阻止用户定位卸载，并在用户日常使用手机时强行拉起默认浏览器打开指定钓鱼页面或第三方未知来源APK安装页。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者伪造广告聚合SDK诱骗两百余款模拟类手游开发者集成并上架Google Play商店 → 2. 玩家下载运行游戏后SDK注册开机完成与屏幕解锁广播连接远控服务器 → 3. 接收指令调用系统API移除游戏桌面图标使用户无法在主屏找到应用卸载入口 → 4. 在后台持续弹出覆盖广告并随时强制唤起浏览器跳转定制凭据钓鱼页或恶意应用侧载页

## 3. 权威披露原话与界面诱骗信号
> Found in 206 Google Play applications with almost 150 million downloads, SimBad removes its icon from the launcher to make it harder to uninstall, displays background ads, and opens a browser with attacker-supplied phishing URLs.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR拦截商店游戏应用在运行期动态禁用自身LAUNCHER图标组件并在无前台交互时监听USER_PRESENT频繁调用外部浏览器打开钓鱼链接。

## 5. 权威一手信源
- [SimBad: A Rogue Adware and Phishing Campaign On Google Play](https://research.checkpoint.com/2019/simbad-a-rogue-adware-campaign-on-google-play/)
