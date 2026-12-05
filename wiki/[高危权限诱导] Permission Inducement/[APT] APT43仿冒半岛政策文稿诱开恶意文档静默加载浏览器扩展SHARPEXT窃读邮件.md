---
title: "[APT] APT43仿冒半岛政策文稿诱开恶意文档静默加载浏览器扩展SHARPEXT窃读邮件"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-56A"
category: "[高危权限诱导] Permission Inducement"
is_apt: true
region: "韩美欧外交与核政策学者"
date: "2023-03"
ui_self_check: "受害者在收到仿冒对口机构的半岛政策审阅邮件与文档界面，被学术审稿话术诱导打开带宏/脚本诱饵文档，导致Chrome/Edge被加载SHARPEXT扩展并在其浏览网页邮箱时实时外传邮件。"
tags:
  - "Hop-56A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] APT43仿冒半岛政策文稿诱开恶意文档静默加载浏览器扩展SHARPEXT窃读邮件

## 0. §四.4 界面诱骗一句话自检
> 受害者在收到仿冒对口机构的半岛政策审阅邮件与文档界面，被学术审稿话术诱导打开带宏/脚本诱饵文档，导致Chrome/Edge被加载SHARPEXT扩展并在其浏览网页邮箱时实时外传邮件。

## 1. 事件摘要与核心载体
Mandiant 与 Volexity（SharpTongue）披露朝鲜关联组织 APT43 针对外交与核政策学者的终端窃密链：搜集学者公开履历伪造同行审稿鱼叉邮件，诱导打开定制文稿执行脚本篡改浏览器首选项并静默加载恶意扩展 SHARPEXT，趁受害者在日常界面正常点开 Gmail / AOL 网页邮件阅读时直接抓取 DOM 内容回传。

## 2. 端侧交互行为链（4 阶段）
1. 针对半岛与核政策专家定制仿冒对口学术机构的审稿鱼叉邮件 → 2. 诱导目标打开诱饵文档并启用内容触发初始 VBS/PowerShell 脚本 → 3. 关闭浏览器篡改配置文件静默侧载开启开发者模式的恶意扩展 SHARPEXT → 4. 受害者日常登录浏览网页邮箱界面时，扩展直接在前端逐封抓取邮件与附件。

## 3. 权威披露原话与界面诱骗信号
> Rather, the malware directly inspects and exfiltrates data from a victim's webmail account as they browse it.

## 4. 3B Agent 端侧防御与检测要点
端侧持续巡检 Chrome/Edge `Preferences` 与 `--load-extension` 启动参数，阻断本地脚本非交互式注入未签名开发者扩展读取高敏邮箱 DOM。

## 5. 权威一手信源
- [Volexity: SharpTongue Deploys Mail-Stealing Browser Extension SHARPEXT](https://www.volexity.com/blog/2022/07/28/sharptongue-deploys-clever-mail-stealing-browser-extension-sharpext/)
- [Google Cloud Mandiant: APT43 North Korean Espionage Operations](https://cloud.google.com/blog/topics/threat-intelligence/apt43-north-korea-cybercrime-espionage)
