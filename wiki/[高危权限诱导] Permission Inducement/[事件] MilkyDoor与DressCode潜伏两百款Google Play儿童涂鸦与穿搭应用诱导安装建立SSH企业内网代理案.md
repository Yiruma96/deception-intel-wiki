---
title: "[事件] MilkyDoor与DressCode潜伏两百款Google Play儿童涂鸦与穿搭应用诱导安装建立SSH企业内网代理案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球企业与个人终端"
date: "2017-04"
hop: "Hop-89A"
ui_self_check: "企业员工在个人自带办公手机上从Google Play安装热门儿童绘本、涂鸦或穿搭指南应用（单款下载最高达百万次）正常浏览内容时，后台静默通过22端口建立SSH远程端口转发与SOCKS内网跳板。"
---

# [事件] MilkyDoor与DressCode潜伏两百款Google Play儿童涂鸦与穿搭应用诱导安装建立SSH企业内网代理案

## 0. §四.4 界面诱骗一句话自检
> 企业员工在个人自带办公手机上从Google Play安装热门儿童绘本、涂鸦或穿搭指南应用（单款下载最高达百万次）正常浏览内容时，后台静默通过22端口建立SSH远程端口转发与SOCKS内网跳板。

## 1. 事件摘要与核心载体
趋势科技披露DressCode继任者MilkyDoor（ANDROIDOS_MILKYDOOR.A）重打包混入200款Google Play儿童读物、涂鸦游戏与时尚穿搭指南应用（单款安装量达50万至100万）；受害者受热门娱乐界面吸引下载授予基础网络权限并连入公司办公Wi-Fi后，木马静默通过SSH 22端口加密建立远程端口转发与SOCKS代理服务器，使外部黑客直接穿透防火墙扫描入侵企业内网。

## 2. 端侧交互行为链（4 阶段）
1. 重打包200款儿童绘本、涂鸦工具与穿搭指南应用上架Google Play官方商店引流 → 2. 员工与普通用户在手机上正常打开休闲娱乐界面使用而毫无后台异常告警感知 → 3. 木马检测终端接入局域网环境后静默启动SOCKS代理并通过SSH加密建立远程端口转发 → 4. 外部攻击者借受控手机作为内网跳板直接探测访问企业内部私有服务器与敏感资产

## 3. 权威披露原话与界面诱骗信号
> Trend Micro found 200 unique Android apps on Google Play masquerading as children's books, style guides, and Doodle apps embedded with MilkyDoor, setting up SOCKS proxies and SSH remote port forwarding without user knowledge to infiltrate enterprise internal networks.

## 4. 3B Agent 端侧防御与检测要点
在BYOD办公终端结合SG + HSDR监测休闲娱乐与儿童类应用异常拉起本地SOCKS代理监听及长时维持SSH远程端口转发隧道的跳板行为。

## 5. 权威一手信源
- [DressCode Android Malware Successor MilkyDoor Turns 200 Google Play Apps into Enterprise SOCKS Proxies](https://www.trendmicro.com/en_us/research/17/d/dresscode-android-malware-finds-successor-milkydoor.html)
