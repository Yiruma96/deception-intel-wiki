---
title: "[事件] Android 12+硬件网卡NAT-T保活卸载机制绕过系统VpnService全局锁定模式导致加密隧道外流量逃逸剖析案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球（波及绝大多数Android 12+硬件卸载机型）"
date: "2026-07"
hop: "Hop-103A"
ui_self_check: "高敏用户在Android系统设置中开启“始终开启的VPN（Always-on VPN）”并勾选“屏蔽未通过VPN连接的流量（Block connections without VPN）”，以为本机恶意软件或监控插件无法绕过VPN防火墙直连外网，实则底层硬件NAT-T保活卸载通道可绕过VPN锁定泄露真实IP。"
---

# [事件] Android 12+硬件网卡NAT-T保活卸载机制绕过系统VpnService全局锁定模式导致加密隧道外流量逃逸剖析案

## 0. §四.4 界面诱骗一句话自检
> 高敏用户在Android系统设置中开启“始终开启的VPN（Always-on VPN）”并勾选“屏蔽未通过VPN连接的流量（Block connections without VPN）”，以为本机恶意软件或监控插件无法绕过VPN防火墙直连外网，实则底层硬件NAT-T保活卸载通道可绕过VPN锁定泄露真实IP。

## 1. 事件摘要与核心载体
安全研究员Armin Šupuk在2026年7月发表的Android全系设备级架构安全研究揭示了`VpnService`最高安全模式（Always-on VPN Lockdown）的底层穿透风险：在Android端侧安全与企业管控架构中，用户经`VpnService.prepare()`授权开启全局VPN并在系统设置启用“阻断非VPN连接（Lockdown）”常被用于防止本机潜在间谍应用直连C2或暴露真实位置；然而研究发现绝大多数Android 12+智能手机启用的硬件网卡`NAT-T Keepalive Offload`（UDP 4500端口NAT穿透保活卸载）下沉至基带/Wi-Fi芯片固件执行，脱离了Linux内核路由表与`netd`的VPN UID强绑定策略管控，导致攻击者或侧信道可通过该硬件卸载原语击穿VPN全局锁定边界暴露设备真实公网地址。

## 2. 端侧交互行为链（4 阶段）
1. 用户或企业MDM在Android 12+终端授权配置`BIND_VPN_SERVICE`客户端并在系统设置开启Always-on VPN与“阻断非VPN流量”锁定开关 → 2. 端侧界面持续展示状态栏小钥匙图标与“已全局锁定保护所有网络流量”的强安全视觉承诺 → 3. 本机非特权组件或网络探测路径触发Android硬件连接层的`NAT-T Keepalive Offload`保活数据包卸载接口 → 4. 硬件固件直接绕过内核`Vpn`路由策略将UDP报文从物理蜂窝/Wi-Fi网卡明文发出，击穿VPN锁定防线导致真实IP与位置去匿名化

## 3. 权威披露原话与界面诱骗信号
> Armin Šupuk于2026年7月发布的实测论文证实，绝大多数Android 12+设备上的NAT-T Keepalive硬件卸载机制存在架构级暴露缺陷，可绕过基于BIND_VPN_SERVICE与VpnService.prepare()建立的系统级VPN Lockdown强制阻断策略。

## 4. 3B Agent 端侧防御与检测要点
在端侧3B Agent与高安全企业基线中明确警示用户与管理员：单靠应用层`VpnService`全局锁定无法抵御基带/Wi-Fi硬件卸载侧信道逃逸，针对不受信任的已侧载应用须结合`ConnectivityManager`按UID彻底吊销`INTERNET`套接字权限或禁用未授权Socket创建。

## 5. 权威一手信源
- [Android NAT-T Keepalive Offload Bypasses VPN Lockdown Across Most Android 12+ Devices - Armin Šupuk](https://supuk.ch/papers/android-natt-keepalive-vpn-bypass)
