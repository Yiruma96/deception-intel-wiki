---
title: "[事件] 网页恶意广告与推送弹窗伪造McAfee高危病毒扫描警报恐吓中老年用户点击续费盗刷案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "北美 / 欧洲 / 全球"
date: "2026-10"
hop: "Hop-73B"
ui_self_check: "未安装相关杀软的受害者在浏览器弹出的伪造McAfee高危病毒感染与订阅过期全屏红色警告界面中，被检测到木马病毒需立即续费清除的闪烁恐吓弹窗诱导，点击续费按钮并在伪造收银台输入信用卡信息或运行恶意程序。"
---

# [事件] 网页恶意广告与推送弹窗伪造McAfee高危病毒扫描警报恐吓中老年用户点击续费盗刷案

## 0. §四.4 界面诱骗一句话自检
> 未安装相关杀软的受害者在浏览器弹出的伪造McAfee高危病毒感染与订阅过期全屏红色警告界面中，被检测到木马病毒需立即续费清除的闪烁恐吓弹窗诱导，点击续费按钮并在伪造收银台输入信用卡信息或运行恶意程序。

## 1. 事件摘要与核心载体
Cybernews与Malwarebytes披露持续肆虐的假冒McAfee与Norton病毒扫描恐吓软件战役：攻击者利用广告轮播与浏览器通知权限向未安装该杀软的设备狂弹“McAfee高危病毒警报与订阅已过期”弹窗，恐吓用户点击购买虚假续费包盗刷信用卡。

## 2. 端侧交互行为链（4 阶段）
1. 通过恶意广告轮播或滥用网页通知权限在桌面与浏览器弹出红色病毒警报 → 2. 播放伪造全盘扫描动画谎称发现多处木马且安全防护订阅已过期失效 → 3. 闪烁倒计时按钮施压恐慌的中老年用户点击立即续费或运行清理程序 → 4. 重定向至欺诈收银台骗取高额无效订阅费并盗取信用卡全套资料

## 3. 权威披露原话与界面诱骗信号
> The McAfee virus pop-up scam, also known as the McAfee critical virus alert, is scareware that leverages fear and panic to get you to act fast, download malicious files, or hastily enter valuable personal information.

## 4. 3B Agent 端侧防御与检测要点
端侧视觉检测智能体应识别浏览器网页与推送通知仿冒本地桌面杀毒软件系统弹窗的恐吓特征，静默清理恶意站点通知授权并拦截付款。

## 5. 权威一手信源
- [How to Get Rid of Fake McAfee Virus Pop-Ups (Scareware Analysis) - Cybernews](https://cybernews.com/malware/remove-mcafee-virus-pop-ups/)
