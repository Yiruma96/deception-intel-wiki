---
title: "[APT] Earth Empusa水坑投递ActionSpy伪装热门视频应用Ekran诱导开启无障碍虚拟按钮窃取微信与QQ聊天案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "中亚与周边地区"
date: "2020-06"
hop: "Hop-87B"
ui_self_check: "受害者在被入侵新闻站点击下载框安装外观功能与正版一致的Ekran视频应用，被伪装名为VirtualButton的辅助服务提示诱导开启无障碍权限后微信与QQ聊天页被实时抓取。"
---

# [APT] Earth Empusa水坑投递ActionSpy伪装热门视频应用Ekran诱导开启无障碍虚拟按钮窃取微信与QQ聊天案

## 0. §四.4 界面诱骗一句话自检
> 受害者在被入侵新闻站点击下载框安装外观功能与正版一致的Ekran视频应用，被伪装名为VirtualButton的辅助服务提示诱导开启无障碍权限后微信与QQ聊天页被实时抓取。

## 1. 事件摘要与核心载体
趋势科技披露Earth Empusa组织利用水坑网站与高仿下载页分发伪装热门视频应用Ekran的ActionSpy间谍木马（基于VirtualApp沙箱封装正版视频客户端保证正常观影）；应用诱导用户在系统设置中开启伪装为“VirtualButton”的AccessibilityService无障碍服务，每当检测到微信、QQ、WhatsApp与Viber发生窗口滚动或内容变更时立即解析提取双方聊天全文。

## 2. 端侧交互行为链（4 阶段）
1. 水坑劫持网站弹出高仿安卓应用下载落地页诱导目标侧载捆绑VirtualApp的伪装Ekran视频包 → 2. 前台正常加载正版Ekran流媒体视频播放界面维持完整的日常观影体验 → 3. 引导用户进入无障碍设置开启伪装成系统虚拟按键助手VirtualButton的AccessibilityService → 4. 监听VIEW_SCROLLED与WINDOW_CONTENT_CHANGED事件实时抓取微信、QQ与WhatsApp屏幕聊天记录

## 3. 权威披露原话与界面诱骗信号
> ActionSpy impersonates a legitimate video app called Ekran with the same appearance and features; once the user enables the Accessibility service disguised as VirtualButton, it monitors VIEW_SCROLLED and WINDOW_CONTENT_CHANGED events to parse chat contents from WeChat, QQ, WhatsApp, and Viber.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR检测利用VirtualApp应用层沙箱寄生正版影音程序并以虚拟按键名义申请AccessibilityService跨进程遍历即时通讯UI控件树的行为。

## 5. 权威一手信源
- [Phishing Attacks from Earth Empusa Reveal ActionSpy Android Spyware](https://www.trendmicro.com/en/research/20/f/new-android-spyware-actionspy-revealed-via-phishing-attacks-from-earth-empusa.html)
