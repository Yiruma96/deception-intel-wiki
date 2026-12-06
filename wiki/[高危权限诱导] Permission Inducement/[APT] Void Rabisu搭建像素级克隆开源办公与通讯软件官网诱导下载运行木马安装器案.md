---
title: "[APT] Void Rabisu搭建像素级克隆开源办公与通讯软件官网诱导下载运行木马安装器案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "乌克兰与欧洲"
date: "2023-05"
hop: "Hop-70A"
ui_self_check: "受害者在像素级克隆的KeePass、SolarWinds、PDF阅读器及即时通讯软件下载官网与本地安装向导界面，被获取正版免费办公运维工具的话术诱导点击下载并手动完成安装授权，导致RomCom远控木马植入系统。"
---

# [APT] Void Rabisu搭建像素级克隆开源办公与通讯软件官网诱导下载运行木马安装器案

## 0. §四.4 界面诱骗一句话自检
> 受害者在像素级克隆的KeePass、SolarWinds、PDF阅读器及即时通讯软件下载官网与本地安装向导界面，被获取正版免费办公运维工具的话术诱导点击下载并手动完成安装授权，导致RomCom远控木马植入系统。

## 1. 事件摘要与核心载体
威胁组织Void Rabisu（RomCom）针对乌克兰政务军工及欧洲援乌机构完整复刻KeePass、PDF Reader Pro、SolarWinds及AstraChat等官网并配合搜索广告引流，诱导管理员下载运行带第三方签名的木马安装包驻留RomCom后门。

## 2. 端侧交互行为链（4 阶段）
1. 结合恶意搜索广告与定向链接将目标引流至像素级克隆的热门软件官网 → 2. 克隆页面提供本地化产品介绍与下载按钮诱导获取木马化安装包 → 3. 受害者运行带第三方数字签名的安装向导并手动确认完成安装 → 4. 前台释放正常办公软件掩护并在后台持久化部署RomCom远控后门

## 3. 权威披露原话与界面诱骗信号
> On the RomCom lure sites, targets are offered trojanized versions of legitimate applications, like chat apps such as AstraChat and Signal, PDF readers, remote desktop apps, password managers

## 4. 3B Agent 端侧防御与检测要点
通过企业统一软件制品库管控办公与运维工具来源，校验软件原始厂商签名链并阻断未知发布者签名安装器的组件劫持行为。

## 5. 权威一手信源
- [Void Rabisu's Use of RomCom Backdoor Shows a Growing Shift in Threat Actors' Goals | Trend Micro](https://www.trendmicro.com/en_us/research/23/e/void-rabisu-s-use-of-romcom-backdoor-shows-a-growing-shift-in-th.html)
- [#StopRansomware: Cuba Ransomware (RomCom RAT Counterfeit Applications) | CISA](https://www.cisa.gov/news-events/cybersecurity-advisories/aa22-335a)
