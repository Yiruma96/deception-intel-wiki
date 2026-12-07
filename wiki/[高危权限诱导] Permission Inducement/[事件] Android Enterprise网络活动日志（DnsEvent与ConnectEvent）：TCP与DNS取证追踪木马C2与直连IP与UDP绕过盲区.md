---
title: "[事件] Android Enterprise网络活动日志（DnsEvent与ConnectEvent）：TCP与DNS取证追踪木马C2与直连IP与UDP绕过盲区"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-150A"
ui_self_check: "Android Enterprise网络活动日志规范详述DPC经setNetworkLoggingEnabled()捕获DnsEvent域名解析与ConnectEvent TCP连接，同时明确披露UDP传输与绕过系统网络库直连IP的记录盲区及强制系统监控横幅透明度机制。"
---

# [事件] Android Enterprise网络活动日志（DnsEvent与ConnectEvent）：TCP与DNS取证追踪木马C2与直连IP与UDP绕过盲区

## 0. §四.4 界面诱骗一句话自检
> Android Enterprise网络活动日志规范详述DPC经setNetworkLoggingEnabled()捕获DnsEvent域名解析与ConnectEvent TCP连接，同时明确披露UDP传输与绕过系统网络库直连IP的记录盲区及强制系统监控横幅透明度机制。

## 1. 事件摘要与核心载体
Android Enterprise官方《Network activity logging》说明了自Android 8+（设备所有者）及Android 12+（工作资料所有者与DELEGATION_NETWORK_LOGGING委托应用）提供的原生网络取证能力：通过retrieveNetworkLogs()记录应用调用系统网络库发起的DnsEvent与TCP ConnectEvent（不含个人资料流量），并强制在快捷设置与通知栏向用户披露网络监控状态。文档同时坦诚披露了两处关键对抗盲区：不记录UDP传输，且恶意软件若绕过系统网络API直接发包连接硬编码IP可能规避记录——解释了为何高阶Android木马偏好QUIC/UDP或自建DoH直连C2。

## 2. 端侧交互行为链（4 阶段）
1. 企业安全团队依托Android Enterprise Network activity logging监控受管设备DnsEvent与TCP ConnectEvent以追踪钓鱼落地页与木马C2回连 → 2. 高阶Android银行木马与间谍软件刻意避开系统DNS解析，改用硬编码IP、自定义DoH或UDP/QUIC通道回连以绕过ConnectEvent/DnsEvent日志捕获 → 3. 同时流氓DPC亦可能被用于非法开启网络日志监控，而Android原生“设备正在监控网络流量”系统提示则成为暴露流氓管控的关键线索 → 4. 端侧防线应结合底层VPN/防火墙流量遥测补齐UDP与直连IP盲区，并提示用户核查异常出现的设备监控横幅

## 3. 权威披露核心信号与界面诱骗机制
> Android企业网络活动日志虽可捕获系统库DnsEvent与TCP ConnectEvent，但不记录UDP且可被直连主机绕过，同时强制展示系统监控警示横幅。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需补齐面向UDP/QUIC及硬编码IP直连的恶意C2遥测，并对非企业个人机异常弹出“组织正在监控网络流量”通知发出流氓管控预警。

## 5. 权威一手信源
- [Network activity logging | Android Enterprise](https://developer.android.com/work/dpc/logging)
