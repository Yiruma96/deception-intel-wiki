---
title: "[事件] 恶意安卓VPN应用调用VpnService.Builder.addAddress抢注运营商IMS地址瘫痪满格信号下的VoLTE通话与短信通道案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "北美与全球4G/5G VoLTE运营商网络"
date: "2024-05"
hop: "Hop-105A"
ui_self_check: "受害者在三星或主流Android手机上点击同意开启一款伪装网络工具的VpnService连接后，手机状态栏蜂窝信号依然显示满格正常，但所有银行风控核实电话与VoLTE短信瞬间全部无法呼入呼出，彻底沦为信息孤岛任由后台木马盗刷。"
---

# [事件] 恶意安卓VPN应用调用VpnService.Builder.addAddress抢注运营商IMS地址瘫痪满格信号下的VoLTE通话与短信通道案

## 0. §四.4 界面诱骗一句话自检
> 受害者在三星或主流Android手机上点击同意开启一款伪装网络工具的VpnService连接后，手机状态栏蜂窝信号依然显示满格正常，但所有银行风控核实电话与VoLTE短信瞬间全部无法呼入呼出，彻底沦为信息孤岛任由后台木马盗刷。

## 1. 事件摘要与核心载体
密歇根州立大学（MSU）移动核心网安全形式化与实证研究揭示了滥用Android标准`VpnService`接口瘫痪底层电信级基础通信（IMS：IP多媒体子系统）的隐蔽拒绝服务与欺诈辅助机制：恶意VPN应用仅需诱导用户在常规`VpnService`授权框点击一次确定，无需任何root权限即可在创建虚拟网卡时调用`VpnService.Builder.addAddress()`，故意将蜂窝运营商分配给语音与短信核心网的潜在**IMS IP地址段**强行绑定指派至恶意本地VPN虚拟接口；在三星Galaxy等多款主流机型与运营商实测中，尽管受害者手机界面依然显示蜂窝信号满格，整机的IMS承载层已被本地VPN接口路由劫持截断，导致所有基于IMS的VoLTE语音来电与短信彻底瘫痪（攻击者借此在盗刷期间完美阻断银行语音告警与持卡人挂失呼出）。

## 2. 端侧交互行为链（4 阶段）
1. 诱导用户安装伪装安全加速或网络优化工具的APK并在系统弹窗中点击允许建立`VpnService`连接 → 2. 木马探测目标设备所属移动运营商网络特征，枚举推算该网段潜在的IMS（VoLTE/SMSoIP）核心服务IP地址池 → 3. 调用公开API `VpnService.Builder.addAddress()`将上述IMS IP地址直接强行绑定到恶意应用的本地TUN虚拟网卡接口 → 4. 在手机信号格看似完全满格正常的情况下静默阻断底层IMS信令与媒体流，使受害者无法接听银行风控电话或收发IMS短信

## 3. 权威披露原话与界面诱骗信号
> 移动网络架构安全实证研究证实，恶意VPN应用通过VpnService.Builder.addAddress将潜在的运营商IMS IP地址指派给本地VPN虚拟接口，可在蜂窝信号显示正常的情况下导致多品牌Android终端彻底丧失IMS语音通话与短信服务。

## 4. 3B Agent 端侧防御与检测要点
在Android框架层`ConnectivityService`与端侧HSDR中建立电信级保留网段保护墙：严禁第三方应用层`VpnService.Builder`通过`addAddress`或`addRoute`抢注与当前蜂窝基带IMS APN子网冲突的IP地址段。

## 5. 权威一手信源
- [Abusing Android VpnService.Builder.addAddress to Hijack Carrier IMS IPs and Deny Calls/Texts - MSU Research](https://d.lib.msu.edu/etd/53377)
