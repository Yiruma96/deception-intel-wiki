---
title: "[事件] TangleBot借停电与防疫短信弹浏览器插件更新浮层诱装木马窃密"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-52A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "美国/加拿大"
date: "2021-10"
ui_self_check: "受害者在点击停电预警或防疫政策短信后打开的网页对话框中，被“设备Adobe Flash Player版本过期需立即更新方可查看内容”的弹窗话术诱导，连续点击未知来源安装与高危权限确认框并在后续网银覆盖层中输入账户密码。"
tags:
  - "Hop-52A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] TangleBot借停电与防疫短信弹浏览器插件更新浮层诱装木马窃密

## 0. §四.4 界面诱骗一句话自检
> 受害者在点击停电预警或防疫政策短信后打开的网页对话框中，被“设备Adobe Flash Player版本过期需立即更新方可查看内容”的弹窗话术诱导，连续点击未知来源安装与高危权限确认框并在后续网银覆盖层中输入账户密码。

## 1. 事件摘要与核心载体
Proofpoint 与 Cloudmark 披露针对美加安卓用户的 TangleBot 短信木马：发送电网停电通知或法规短信，点击后弹出过期 Adobe Flash 插件更新网页浮层，诱导用户连续点击至少 9 个系统授权框侧载木马并注入高仿网银钓鱼覆盖层。

## 2. 端侧交互行为链（4 阶段）
1. 投递伪装公共电网停电通知或新规告警短信诱导点击链接 → 2. 落地页弹出 Adobe Flash Player 过期需更新的伪造网页提示框下发 APK → 3. 诱导用户连续点击 9 道未知来源安装及通话、短信、录屏与无障碍授权框 → 4. 监控金融应用启动并动态渲染高仿 HTML 登录覆盖层窃取凭证。

## 3. 权威披露原话与界面诱骗信号
> Should a user fall victim and click on the link in the message, a website appears notifying the user that the Adobe Flash Player on the device is out of date and must be updated.

## 4. 3B Agent 端侧防御与检测要点
page-tagger 精准识别移动端早已淘汰的 Flash 插件更新网页弹窗话术；3B Agent 对短信链接触发 APK 下载且连续弹出多级高危敏感权限框的链条实施一键熔断。

## 5. 权威一手信源
- [Proofpoint: Mobile Malware TangleBot Untangled](https://www.proofpoint.com/us/blog/threat-insight/mobile-malware-tanglebot-untangled)
- [Cloudmark: TangleBot SMS Malware Targets US and Canada](https://www.cloudmark.com/en/blog/malware/tanglebot-new-advanced-sms-malware-targets-mobile-users-across-us-and-canada-covid-19)
