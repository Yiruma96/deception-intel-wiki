---
title: "[事件] 恶意搜索广告高仿PuTTY与Teams运维工具官网诱导安装Oyster后门"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-53A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧美企业IT与运维人员"
date: "2025-07"
ui_self_check: "受害者在Google或Bing搜索进入的高仿IT运维工具官网下载界面，被“下载最新版PuTTY、WinSCP或Microsoft Teams官方安装程序”界面与真软件向导掩护欺骗，下载双击捆绑Oyster后门的伪装安装包。"
tags:
  - "Hop-53A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 恶意搜索广告高仿PuTTY与Teams运维工具官网诱导安装Oyster后门

## 0. §四.4 界面诱骗一句话自检
> 受害者在Google或Bing搜索进入的高仿IT运维工具官网下载界面，被“下载最新版PuTTY、WinSCP或Microsoft Teams官方安装程序”界面与真软件向导掩护欺骗，下载双击捆绑Oyster后门的伪装安装包。

## 1. 事件摘要与核心载体
Arctic Wolf、Rapid7 与 Sekoia 披露围猎企业 IT 管理员的 Oyster（Broomstick / CleanUpLoader）恶意广告与 SEO 投毒行动：置顶仿冒 PuTTY、WinSCP 与 Teams 下载站（如 updaterputty[.]com），下发带空壳企业有效数字签名的安装包，前台正常拉起真实软件安装向导，后台释放 DLL 建立持久化为 Rhysida 勒索铺路。

## 2. 端侧交互行为链（4 阶段）
1. 运维人员在 Google/Bing 搜索 PuTTY 或 Teams 时命中置顶恶意广告词条 → 2. 高仿下载页下发带第三方商业公司有效 Authenticode 签名的伪装安装包 → 3. 双击运行后前台正常弹出真实软件安装向导消除戒心，后台释放恶意 DLL → 4. 借 rundll32 注册定时计划任务驻留 Oyster 后门并横向枚举内网。

## 3. 权威披露原话与界面诱骗信号
> Arctic Wolf has observed a search engine optimization (SEO) poisoning and malvertising campaign promoting malicious websites hosting trojanized versions of legitimate IT tools such as PuTTY and WinSCP.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体交叉校验软件下载域名与安装包数字签名主体（识别商贸空壳公司签名著名开源运维工具的背离），拦截安装器派生 rundll32 注册高频计划任务。

## 5. 权威一手信源
- [Arctic Wolf: Malvertising Campaign Delivers Oyster Backdoor](https://arcticwolf.com/resources/blog/malvertising-campaign-delivers-oyster-broomstick-backdoor-via-seo-poisoning-trojanized-tools/)
- [Rapid7: Malvertising Leads to Execution of Oyster Backdoor](https://www.rapid7.com/blog/post/2024/06/17/malvertising-campaign-leads-to-execution-of-oyster-backdoor/)
