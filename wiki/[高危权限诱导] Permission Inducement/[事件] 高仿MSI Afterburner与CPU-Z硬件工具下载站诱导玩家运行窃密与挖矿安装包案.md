---
title: "[事件] 高仿MSI Afterburner与CPU-Z硬件工具下载站诱导玩家运行窃密与挖矿安装包案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-11"
hop: "Hop-69B"
ui_self_check: "游戏玩家与硬件发烧友在克隆硬件门户或高仿MSI Afterburner与CPU-Z下载页面上点击免费下载按钮，手动运行弹出的逼真安装向导后被静默植入窃密木马与后台挖矿程序。"
---

# [事件] 高仿MSI Afterburner与CPU-Z硬件工具下载站诱导玩家运行窃密与挖矿安装包案

## 0. §四.4 界面诱骗一句话自检
> 游戏玩家与硬件发烧友在克隆硬件门户或高仿MSI Afterburner与CPU-Z下载页面上点击免费下载按钮，手动运行弹出的逼真安装向导后被静默植入窃密木马与后台挖矿程序。

## 1. 事件摘要与核心载体
攻击者批量搭建像素级复刻MSI Afterburner显卡超频官网及克隆硬件资讯站的CPU-Z下载页，精准锁定拥有高性能显卡的玩家，诱导点击下载运行捆绑正版安装向导的木马包，同步释放RedLine窃密器与门罗币挖矿程序。

## 2. 端侧交互行为链（4 阶段）
1. 通过搜索广告或推广链接进入高仿显卡超频与硬件检测下载页 → 2. 点击免费下载按钮获取捆绑恶意载荷的伪装安装程序 → 3. 双击运行并跟随真实安装向导界面完成授权安装 → 4. 后台同步释放RedLine窃密器并向系统进程注入挖矿木马

## 3. 权威披露原话与界面诱骗信号
> The TAs behind these campaigns used sophisticated phishing pages that mimic the legitimate MSI Afterburner site to lure the users into downloading coin-miner malware

## 4. 3B Agent 端侧防御与检测要点
仅从主板显卡厂商认证主站获取超频与硬件检测工具，警惕克隆科技资讯站的第三方下载跳转与空闲显卡高占用异常。

## 5. 权威一手信源
- [Fake MSI Afterburner Sites Delivering Coin-Miner - Cyble](https://cyble.com/blog/fake-msi-afterburner-sites-delivering-coin-miner/)
- [Malvertiser copies PC news site to deliver infostealer | ThreatDown](https://www.threatdown.com/blog/malvertiser-copies-pc-news-site-to-deliver-infostealer/)
