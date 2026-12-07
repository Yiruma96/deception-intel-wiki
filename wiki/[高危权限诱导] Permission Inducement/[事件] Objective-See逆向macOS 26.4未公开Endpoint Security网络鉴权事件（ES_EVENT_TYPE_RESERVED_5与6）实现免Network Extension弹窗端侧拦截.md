---
title: "[事件] Objective-See逆向macOS 26.4未公开Endpoint Security网络鉴权事件（ES_EVENT_TYPE_RESERVED_5与6）实现免Network Extension弹窗端侧拦截"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-03"
hop: "Hop-123B"
ui_self_check: "针对传统macOS防火墙必须依赖Network Extension并频繁诱发系统网络扩展授权弹窗的局限，Objective-See逆向发现macOS 26.4在Endpoint Security新增未公开网络AUTH/NOTIFY事件钩子，可直接实现底层出站外联实时阻断。"
---

# [事件] Objective-See逆向macOS 26.4未公开Endpoint Security网络鉴权事件（ES_EVENT_TYPE_RESERVED_5与6）实现免Network Extension弹窗端侧拦截

## 0. §四.4 界面诱骗一句话自检
> 针对传统macOS防火墙必须依赖Network Extension并频繁诱发系统网络扩展授权弹窗的局限，Objective-See逆向发现macOS 26.4在Endpoint Security新增未公开网络AUTH/NOTIFY事件钩子，可直接实现底层出站外联实时阻断。

## 1. 事件摘要与核心载体
Objective-See于2026年3月26日发布深度逆向文章《Building a Firewall ...via Endpoint Security!?》，揭示Apple在macOS 26.4 SDK（ESTypes.h）中新增的多项未公开保留事件（ES_EVENT_TYPE_RESERVED_*）：通过直接订阅并解析事件原始消息体，证实ES_EVENT_TYPE_RESERVED_5与ES_EVENT_TYPE_RESERVED_6实为系统级出站网络连接AUTH与NOTIFY钩子，使端侧安全防护代理无需再依赖传统Network Extension扩展与额外用户交互授权即可在Endpoint Security层直接对所有进程的出站外联实施鉴权监控与拦截。

## 2. 端侧交互行为链（4 阶段）
1. 传统macOS端侧网络拦截需注册Network Extension并引导用户通过多步系统设置审批，部署与防绕过门槛较高 → 2. macOS 26.4在Endpoint Security框架底层引入未公开的ES_EVENT_TYPE_RESERVED_5/6网络事件 → 3. 通过es_subscribe订阅并解析事件载荷证实其提供全机出站连接AUTH阻断与NOTIFY观测能力 → 4. 为端侧HSDR在零额外网络扩展弹窗下实时截断macOS窃密木马外传与C2回连提供新架构路径

## 3. 权威披露核心信号与界面诱骗机制
> 逆向macOS 26.4未公开的ES_EVENT_TYPE_RESERVED_5/6事件证实Endpoint Security现已具备原生出站网络AUTH/NOTIFY拦截能力，无需再依赖Network Extension。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR在macOS 26.4+可结合Endpoint Security网络事件钩子，对刚弹出假密码框或读取Keychain/钱包目录的异常进程在首次发起外部C2外连时直接执行AUTH级阻断。

## 5. 权威一手信源
- [Building a Firewall ...via Endpoint Security!? - Objective-See's Blog](https://objective-see.org/blog/blog_0x86.html)
