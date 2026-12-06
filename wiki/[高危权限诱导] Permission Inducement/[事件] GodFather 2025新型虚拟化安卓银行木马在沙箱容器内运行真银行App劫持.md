---
title: "[事件] GodFather 2025新型虚拟化安卓银行木马在沙箱容器内运行真银行App劫持"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-42A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "土耳其/全球500应用"
date: "2025-06"
tactics: ["Defense Evasion", "Credential Access"]
tags:
  - "Hop-42A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] GodFather 2025新型虚拟化安卓银行木马在沙箱容器内运行真银行App劫持

## 1. 事件摘要与核心载体
Zimperium 2025 年 6 月披露 GodFather 银行木马颠覆性升级：不再依赖传统 HTML 覆盖层伪造登录页，而是在恶意宿主 App 内嵌端侧虚拟化与 Hook 框架，将受害者手机上的正版银行 App（扫描全球近 500 款金融应用）无缝重定向至受控虚拟容器运行，全程实时截获凭证与会话。

## 2. 端侧交互行为链（4 阶段）
1. 诱骗安装内嵌端侧虚拟化框架的 GodFather 恶意宿主应用 → 2. 宿主在隔离沙箱中下载并装载目标正版银行 App 副本 → 3. 受害者点击银行图标时被无感重定向至虚拟容器内的正版银行实例 → 4. 宿主通过运行时 Hook 绕过常规防覆盖检测，直接截获明文凭证并远程操控。

## 3. 权威披露原话与诱骗信号
> Instead of simply mimicking a login screen, the malware installs a malicious "host" application that contains a virtualization framework.

## 4. 3B Agent 端侧防御与检测要点
银行 App 端侧需强化运行环境虚拟化/多开容器完整性校验；系统级安全代理应监测第三方应用拉起克隆虚拟容器劫持金融应用的异常行为。

## 5. 权威一手信源
- [Zimperium: GodFather 2025 Virtualization-Based Android Banking Trojan](https://zimperium.com/blog/your-mobile-app-their-playground-the-dark-side-of-the-virtualization)

### 实测在野样本逆向剖析（直接挂载）
- [GodFather (`com.infosoft.docutain` / `9dfb5b4a`) — 像素级复刻Google Play Protect扫描页与三星深链定位无障碍实测逆向](samples/[sample]%20GodFather_com.infosoft.docutain_9dfb5b4a.md)
- [[[sample] GodFather_ExpressVPN_MYTMuzik_138551cd]] — GodFather 样本（6.10 MB，SDK 31）呈现罕见的“跨品牌三重拼贴伪装”：包名劫持 `com.expressvpn.vpn`、桌面冒充土耳其音乐应用 `MYT Müzik`、无障碍服务类名劫持 `com.viber.voip.InputService`，并内嵌 `OPPO_COMPONENT_SAFE` 厂商适配与 10 类控屏/录屏/锁屏侦测 API。
