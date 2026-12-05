---
title: "[事件] Roaming Mantis包裹短信按系统分流诱装假Chrome更新与iCloud钓鱼"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-52A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "法国/日韩/欧美"
date: "2022-07"
ui_self_check: "受害者在包裹派送异常短信打开的移动网页界面，安卓用户被“需更新Chrome浏览器查看物流”弹窗诱导侧载MoqHao木马，iPhone用户则在高仿Apple ID登录框被诱导输入账密与卡密。"
tags:
  - "Hop-52A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Roaming Mantis包裹短信按系统分流诱装假Chrome更新与iCloud钓鱼

## 0. §四.4 界面诱骗一句话自检
> 受害者在包裹派送异常短信打开的移动网页界面，安卓用户被“需更新Chrome浏览器查看物流”弹窗诱导侧载MoqHao木马，iPhone用户则在高仿Apple ID登录框被诱导输入账密与卡密。

## 1. 事件摘要与核心载体
Sekoia 披露 Roaming Mantis 团伙针对法国等地的短信钓鱼行动（估算法国约 7 万台安卓设备失陷）：群发包裹物流短链并按终端 OS 分流，Android 端弹出假 Chrome 浏览器更新界面诱导侧载 MoqHao（Wroba）远控，iOS 端则重定向至本地化 Apple ID 凭证收割页面。

## 2. 端侧交互行为链（4 阶段）
1. 群发伪造快递包裹派送通知短链短信诱导点击 → 2. 落地页检测设备系统类型执行双路分流 → 3. 安卓端弹出假 Chrome 更新提示诱导开启未知来源安装 MoqHao APK，iOS 端渲染高仿 Apple 登录框 → 4. 窃取短信、通讯录、网银凭据与 iCloud 账号信息。

## 3. 权威披露原话与界面诱骗信号
> The infection chain is geofenced and OS-aware: Android users get prompted to install a fake Chrome browser update (APK), while iPhone users hit a localized Apple ID phishing page.

## 4. 3B Agent 端侧防御与检测要点
端侧拦截短信链接触发的伪装 Chrome 更新 APK 下载，并对移动端非 `apple.com` 域名渲染的 Apple ID 登录表单实施实时阻断。

## 5. 权威一手信源
- [Sekoia: Ongoing Roaming Mantis Smishing Campaign](https://blog.sekoia.io/ongoing-roaming-mantis-smishing-campaign-targeting-france/)
