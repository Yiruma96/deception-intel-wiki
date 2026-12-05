---
title: "[APT] APT36投放Google竞价广告置顶高仿印度政务Kavach双因素认证门户窃密植马"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-56A"
category: "[密码框诱导] Credential Phishing"
is_apt: true
region: "印度政府部门与国防军工人员"
date: "2024-07"
ui_self_check: "印度公职人员在搜索点击置顶付费广告进入的高仿官方Kavach双因素认证门户界面，被政务账号登录框与假客户端下载按钮诱导，提交政务邮箱凭据并运行捆绑CrimsonRAT的安装包。"
tags:
  - "Hop-56A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] APT36投放Google竞价广告置顶高仿印度政务Kavach双因素认证门户窃密植马

## 0. §四.4 界面诱骗一句话自检
> 印度公职人员在搜索点击置顶付费广告进入的高仿官方Kavach双因素认证门户界面，被政务账号登录框与假客户端下载按钮诱导，提交政务邮箱凭据并运行捆绑CrimsonRAT的安装包。

## 1. 事件摘要与核心载体
Zscaler 与 Cisco Talos 披露 Transparent Tribe（APT36）针对印度政府人员的搜索广告钓鱼链：批量注册仿冒印度政府强制使用的官方多因素认证工具 `Kavach` 下载门户域名，购买 Google Ads 将假网站推至印度区搜索榜首，诱使公职人员在逼真门户提交政务账密并下载运行捆绑 CrimsonRAT 与 Limepad 的假认证客户端。

## 2. 端侧交互行为链（4 阶段）
1. 批量注册近似域名像素级克隆印度政府官方 Kavach 双因素认证门户 → 2. 滥用 Google Ads 付费搜索竞价将恶意门户推至印度地区搜索结果最顶部 → 3. 公职人员误入假门户输入政务邮箱凭据并点击下载桌面/移动端认证安装包 → 4. 前台展示常规安装向导，后台校验印度时区后部署 CrimsonRAT 持续窃密。

## 3. 权威披露原话与界面诱骗信号
> The threat actor registered multiple new domains hosting web pages masquerading as the official Kavach app download portal. They abused the Google Ads paid search feature.

## 4. 3B Agent 端侧防御与检测要点
政务内网终端通过统一软件中心分发认证客户端，端侧浏览器对非 `.gov.in`/`.nic.in` 域名承载的 Kavach 登录与下载页实施硬阻断。

## 5. 权威一手信源
- [Zscaler ThreatLabz: Indian Governmental Organizations Targeted by APT-36 Kavach Ads](https://www.zscaler.com/blogs/security-research/apt-36-uses-new-ttps-and-new-tools-target-indian-governmental-organizations)
- [Cisco Talos: Transparent Tribe Fake Kavach Campaign](https://blog.talosintelligence.com/transparent-tribe-new-campaign/)
