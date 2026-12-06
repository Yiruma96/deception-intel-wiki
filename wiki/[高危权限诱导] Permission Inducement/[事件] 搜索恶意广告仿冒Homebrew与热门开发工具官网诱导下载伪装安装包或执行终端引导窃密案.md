---
title: "[事件] 搜索恶意广告仿冒Homebrew与热门开发工具官网诱导下载伪装安装包或执行终端引导窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-01"
hop: "Hop-82B"
ui_self_check: "受害者在搜索广告跳转的高仿Homebrew或开发工具克隆官网上，被官方样式的安装向导话术诱导复制执行终端安装指令或挂载伪装磁盘映像授予系统权限，导致感染窃密木马。"
---

# [事件] 搜索恶意广告仿冒Homebrew与热门开发工具官网诱导下载伪装安装包或执行终端引导窃密案

## 0. §四.4 界面诱骗一句话自检
> 受害者在搜索广告跳转的高仿Homebrew或开发工具克隆官网上，被官方样式的安装向导话术诱导复制执行终端安装指令或挂载伪装磁盘映像授予系统权限，导致感染窃密木马。

## 1. 事件摘要与核心载体
黑产滥用搜索引擎竞价广告将苹果开发者重定向至高仿Homebrew或终端工具克隆页，诱导受害者按页面安装向导运行终端拉取脚本或放行篡改版磁盘映像窃取密钥。

## 2. 端侧交互行为链（4 阶段）
1. 投放显示正版品牌字样的搜索赞助广告劫持开发者流量 → 2. 重定向至像素级克隆官网展示伪装安装向导与磁盘映像 → 3. 受害者按页面指引运行安装流程并在弹窗中授予系统权限 → 4. 植入信息窃取木马或远控后门搜刮开发密钥与浏览器资产

## 3. 权威披露原话与界面诱骗信号
> Once the users land on the malicious page, they are given instructions to install Homebrew on their devices

## 4. 3B Agent 端侧防御与检测要点
端侧智能体应结合浏览器广告跳转来源与剪贴板或下载文件溯源，对仿冒开发工具页面触发的终端拉取和签名篡改包告警。

## 5. 权威一手信源
- [Criminals Use Fake Mac Homebrew Google Ads in New Malicious Campaign - Bitdefender](https://www.bitdefender.com/en-us/blog/hotforsecurity/criminals-use-fake-mac-homebrew-google-ads-in-new-malicious-campaign)
- [ZuRu Resurfaces: Modified Khepri C2 Hides Inside Doctored Termius App - SentinelOne](https://www.sentinelone.com/blog/macos-zuru-resurfaces-modified-khepri-c2-hides-inside-doctored-termius-app/)
