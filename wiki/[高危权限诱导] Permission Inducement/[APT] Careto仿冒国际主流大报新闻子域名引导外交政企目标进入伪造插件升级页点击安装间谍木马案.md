---
title: "[APT] Careto仿冒国际主流大报新闻子域名引导外交政企目标进入伪造插件升级页点击安装间谍木马案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球外交与政企机构"
date: "2014-02"
hop: "Hop-76B"
ui_self_check: "政企与外交人员点击鱼叉邮件中看似主流国际报纸的新闻链接后，在跳转的网页界面被浏览器视频或阅读插件版本过旧需立即点击下载更新的提示诱导，手动下载运行伪装升级包植入高级间谍套件。"
---

# [APT] Careto仿冒国际主流大报新闻子域名引导外交政企目标进入伪造插件升级页点击安装间谍木马案

## 0. §四.4 界面诱骗一句话自检
> 政企与外交人员点击鱼叉邮件中看似主流国际报纸的新闻链接后，在跳转的网页界面被浏览器视频或阅读插件版本过旧需立即点击下载更新的提示诱导，手动下载运行伪装升级包植入高级间谍套件。

## 1. 事件摘要与核心载体
卡巴斯基实验室披露高隐蔽性西语系定向攻击行动，攻击者批量注册高仿卫报、华盛顿邮报及西班牙主流大报的新闻子域名发送时政鱼叉链接，对未命中漏洞利用的目标展示逼真的浏览器插件升级引导页诱骗手动下载安装木马。

## 2. 端侧交互行为链（4 阶段）
1. 向外交使团与研究机构发送嵌入高仿国际主流报纸子域名的热点新闻邮件 → 2. 目标点击新闻标题跳转攻击者控制的定向分流网页 → 3. 页面弹出多媒体或安全浏览插件过期提示框诱导点击下载更新包 → 4. 受害者运行伪装安装程序后被植入全功能监控模块窃取加密通信与办公文档

## 3. 权威披露原话与界面诱骗信号
> These sub-domains simulate sub-sections of the main newspapers in Spain plus some international ones like the Guardian and the Washington Post.

## 4. 3B Agent 端侧防御与检测要点
端侧浏览器防护应对仿冒知名新闻媒体子域名并在正文页弹出独立运行时或插件安装包下载提示的页面实施阻断。

## 5. 权威一手信源
- [The Careto/Mask APT: Frequently Asked Questions - Kaspersky Securelist](https://securelist.com/the-caretomask-apt-frequently-asked-questions/58254/)
- [The Mask: unveiling the world's most sophisticated APT campaign - Kaspersky Official Blog](https://www.kaspersky.com/blog/the-mask-unveiling-the-worlds-most-sophisticated-apt-campaign/3723/)
