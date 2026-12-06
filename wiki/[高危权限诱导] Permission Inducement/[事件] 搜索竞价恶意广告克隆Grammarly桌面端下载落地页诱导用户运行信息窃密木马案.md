---
title: "[事件] 搜索竞价恶意广告克隆Grammarly桌面端下载落地页诱导用户运行信息窃密木马案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "北美"
date: "2022-12"
hop: "Hop-79B"
ui_self_check: "职场与学术用户在点击搜索置顶推广进入的克隆Grammarly桌面端下载页面上被免费安装写作助手界面诱导下载并运行填充超大体积的窃密木马安装包。"
---

# [事件] 搜索竞价恶意广告克隆Grammarly桌面端下载落地页诱导用户运行信息窃密木马案

## 0. §四.4 界面诱骗一句话自检
> 职场与学术用户在点击搜索置顶推广进入的克隆Grammarly桌面端下载页面上被免费安装写作助手界面诱导下载并运行填充超大体积的窃密木马安装包。

## 1. 事件摘要与核心载体
攻击者利用伪装白站过审搜索引擎竞价广告，在用户点击Grammarly推广结果时校验点击标识并服务端重定向至克隆官网落地页，诱导用户下载安装捆绑正版软件且体积膨胀规避沙箱检测的Raccoon窃密木马。

## 2. 端侧交互行为链（4 阶段）
1. 竞价劫持写作助手搜索词并通过白站校验广告点击参数隐蔽跳转 → 2. 展示像素级复刻的Grammarly桌面客户端官方下载页面 → 3. 诱导用户下载运行填充零字节规避云沙箱扫描的超大安装包 → 4. 前台正常安装写作助手同时后台静默执行窃密木马盗取账密

## 3. 权威披露原话与界面诱骗信号
> Installing the Grammarly branded malware will actually install a copy

## 4. 3B Agent 端侧防御与检测要点
识别搜索引擎广告链路中的一次性服务端隐蔽跳转与品牌克隆落地页，对异常体积膨胀且捆绑双可执行程序的安装包实施动态行为拦截。

## 5. 权威一手信源
- [Guardio Labs - MasquerAds Abused by Threat Actors](https://guard.io/labs/masquerads-googles-ad-words-massively-abused-by-threat-actors-targeting-organizations-gpus)
- [The Hacker News - New Malvertising Campaign via Google Ads Targets Popular Software](https://thehackernews.com/2022/12/new-malvertising-campaign-via-google.html)
