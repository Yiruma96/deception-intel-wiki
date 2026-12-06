---
title: "[事件] OysterLoader借搜索恶意广告高仿PuTTY与WinSCP下载站诱导运维安装后门案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-07"
hop: "Hop-69B"
ui_self_check: "受害者在搜索引擎置顶赞助广告跳转的高仿PuTTY与WinSCP官方下载页面上，被伪装成正版远程运维工具最新版下载按钮的界面话术欺骗，主动点击下载并运行木马化安装程序而植入后门。"
---

# [事件] OysterLoader借搜索恶意广告高仿PuTTY与WinSCP下载站诱导运维安装后门案

## 0. §四.4 界面诱骗一句话自检
> 受害者在搜索引擎置顶赞助广告跳转的高仿PuTTY与WinSCP官方下载页面上，被伪装成正版远程运维工具最新版下载按钮的界面话术欺骗，主动点击下载并运行木马化安装程序而植入后门。

## 1. 事件摘要与核心载体
攻击者通过搜索引擎恶意广告与SEO投毒针对检索PuTTY与WinSCP的IT运维人员投放置顶链接，跳转至像素级复刻官方排版的虚假下载落地页，诱导下载运行木马化安装包静默驻留OysterLoader（Broomstick）多阶段后门。

## 2. 端侧交互行为链（4 阶段）
1. 检索远程运维工具触发搜索引擎置顶恶意赞助广告 → 2. 跳转高仿PuTTY或WinSCP官方下载落地页诱导点击下载按钮 → 3. 双击运行木马化安装程序完成本机授权执行 → 4. 后台静默释放并持久化驻留OysterLoader后门回连远控节点

## 3. 权威披露原话与界面诱骗信号
> These fake sites aim to trick unsuspecting users—often IT professionals—into downloading and executing Trojanized installers.

## 4. 3B Agent 端侧防御与检测要点
禁止依赖搜索引擎赞助广告获取系统管理工具，在终端侧校验数字签名发布者身份并拦截未知安装器释放的异常动态库加载行为。

## 5. 权威一手信源
- [Malvertising Campaign Delivers Oyster/Broomstick Backdoor via SEO Poisoning and Trojanized Tools | Arctic Wolf](https://arcticwolf.com/resources/blog/malvertising-campaign-delivers-oyster-broomstick-backdoor-via-seo-poisoning-trojanized-tools/)
- [OysterLoader Unmasked: The Multi-Stage Evasion Loader - Sekoia](https://www.sekoia.com/blog/oysterloader-unmasked-the-multi-stage-evasion-loader)
