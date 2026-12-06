---
title: "[事件] SandStrike安卓间谍软件伪装波斯语安全虚拟专网诱导确认VpnService隧道窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "伊朗与中东"
date: "2022-11"
hop: "Hop-83A"
ui_self_check: "受害者在伪装为宗教内容访问工具的虚拟专网应用内，被突破网络封锁安全浏览受限宗教资源的话术诱导，点击确认了安卓系统VpnService网络连接请求并授予通讯录与通话记录访问权限。"
---

# [事件] SandStrike安卓间谍软件伪装波斯语安全虚拟专网诱导确认VpnService隧道窃密案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装为宗教内容访问工具的虚拟专网应用内，被突破网络封锁安全浏览受限宗教资源的话术诱导，点击确认了安卓系统VpnService网络连接请求并授予通讯录与通话记录访问权限。

## 1. 事件摘要与核心载体
攻击者借宗教社交频道分发伪装虚拟专网的SandStrike安卓应用，诱导波斯语信徒批准系统隧道连接请求接入受控节点，暗中窃取通话记录与联系人列表。

## 2. 端侧交互行为链（4 阶段）
1. 社交频道借宗教图文诱饵诱导侧载虚拟专网安卓应用 → 2. 弹窗以突破网络封锁为由诱导确认VpnService连接请求与敏感权限 → 3. 接入攻击者自建虚拟专网基础设施维持隐蔽驻留 → 4. 后台回传通讯录与通话记录并执行远程文件指令

## 3. 权威披露原话与界面诱骗信号
> SandStrike is distributed as a means to access resources about the Baháʼí religion that are banned in Iran. It provides victims with a VPN connection that can be used to browse these resources. The spyware itself collects various data from the victims’ devices, such as call logs or lists of contacts.

## 4. 3B Agent 端侧防御与检测要点
关联检测非官方签名侧载虚拟专网应用建立隧道后高频外传通讯录与通话记录的跨权限异常行为。

## 5. 权威一手信源
- [Kaspersky Securelist: APT trends report Q3 2022](https://securelist.com/apt-trends-report-q3-2022/107787/)
- [Kaspersky: New SandStrike spyware targets Android users with booby-trapped VPN application](https://www.kaspersky.com/about/press-releases/new-sandstrike-spyware-targets-android-users-with-booby-trapped-vpn-application)
