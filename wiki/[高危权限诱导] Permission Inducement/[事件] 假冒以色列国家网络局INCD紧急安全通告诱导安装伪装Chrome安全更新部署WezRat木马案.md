---
title: "[事件] 假冒以色列国家网络局INCD紧急安全通告诱导安装伪装Chrome安全更新部署WezRat木马案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "以色列"
date: "2024-11"
hop: "Hop-71A"
ui_self_check: "以色列政企员工在收到仿冒以色列国家网络局INCD安全预警邮件及跳转的伪造Google Chrome紧急更新页面中，被修复高危零日漏洞必须立即下载安装补丁的话术欺骗，手动下载并运行伪装安装包导致WezRat远控木马驻留。"
---

# [事件] 假冒以色列国家网络局INCD紧急安全通告诱导安装伪装Chrome安全更新部署WezRat木马案

## 0. §四.4 界面诱骗一句话自检
> 以色列政企员工在收到仿冒以色列国家网络局INCD安全预警邮件及跳转的伪造Google Chrome紧急更新页面中，被修复高危零日漏洞必须立即下载安装补丁的话术欺骗，手动下载并运行伪装安装包导致WezRat远控木马驻留。

## 1. 事件摘要与核心载体
Check Point披露针对以色列机构的定向诱骗行动：攻击者冒充以色列国家网络局（INCD）群发紧急网络安全通告邮件，引导收件人进入伪造的Google Chrome安全补丁更新页下载运行安装程序，在终端静默植入模块化WezRat窃密远控木马。

## 2. 端侧交互行为链（4 阶段）
1. 冒充以色列国家网络局INCD官方名义向政企员工群发紧急安全预警邮件 → 2. 邮件内嵌链接跳转至高仿Google Chrome浏览器关键安全更新落地页 → 3. 以修复在野高危漏洞为由诱导受害者手动点击下载并运行更新安装包 → 4. 后台静默部署WezRat模块化远控执行键盘记录、截屏与Cookie窃取

## 3. 权威披露原话与界面诱骗信号
> multiple emails impersonating the Israeli National Cyber Directorate (INCD) were sent to various Israeli organizations.

## 4. 3B Agent 端侧防御与检测要点
国家级网安机构绝不会通过邮件外链分发浏览器独立安装包，终端侧应阻断非官方签名更新器执行并核验发件域DMARC认证。

## 5. 权威一手信源
- [Malware Spotlight: A Deep-Dive Analysis of WezRat - Check Point Research](https://research.checkpoint.com/2024/wezrat-malware-deep-dive/)
