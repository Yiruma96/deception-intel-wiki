---
title: "[事件] 911 S5僵尸网络伪装MaskVPN与DewVPN免费加速器诱导批准VpnService沦为犯罪代理案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-05"
hop: "Hop-85A"
ui_self_check: "受害者在MaskVPN与DewVPN免费不限速匿名上网界面点击一键连接，批准系统VpnService连接弹窗后终端被静默挂载为犯罪住宅代理出口。"
---

# [事件] 911 S5僵尸网络伪装MaskVPN与DewVPN免费加速器诱导批准VpnService沦为犯罪代理案

## 0. §四.4 界面诱骗一句话自检
> 受害者在MaskVPN与DewVPN免费不限速匿名上网界面点击一键连接，批准系统VpnService连接弹窗后终端被静默挂载为犯罪住宅代理出口。

## 1. 事件摘要与核心载体
911 S5僵尸网络运营者通过推广MaskVPN、DewVPN与PaladinVPN等多款免费虚拟专网客户端及捆绑安装包，诱导终端用户点击一键连接并确认VpnService隧道授权，在全球190余国将超1900万个住宅IP静默变为网络犯罪团伙实施金融盗刷与撞库攻击的代理出口节点。

## 2. 端侧交互行为链（4 阶段）
1. 独立下载站与捆绑软件分发MaskVPN和DewVPN免费加速器安装包 → 2. 客户端主界面展示免费不限速一键连接按钮触发VpnService授权框 → 3. 用户批准虚拟专网连接后程序在后台建立持久化反向代理控制通道 → 4. 终端住宅IP被挂入地下代理池双向转发外部金融欺诈与攻击流量

## 3. 权威披露原话与界面诱骗信号
> 911 S5 and Cloud Router used several free VPN brands to lure consumers into installing the proxy service, including MaskVPN, DewVPN, PaladinVPN, Proxygate, Shield VPN, and ShineVPN.

## 4. 3B Agent 端侧防御与检测要点
在VpnService会话激活后结合SG + HSDR实时监测与本机前台浏览无关的异常入站中继连接及住宅代理转发流量。

## 5. 权威一手信源
- [911 S5 Botnet Dismantled and Its Administrator Arrested in Coordinated International Operation](https://www.justice.gov/archives/opa/pr/911-s5-botnet-dismantled-and-its-administrator-arrested-coordinated-international-operation)
- [Is Your Computer Part of 'The Largest Botnet Ever?'](https://krebsonsecurity.com/2024/05/is-your-computer-part-of-the-largest-botnet-ever/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_202612_TurboVPN_CoralCobra_Stage1_4Perm_ForgedMapsMe_8292c7ee|Android 2026-12 TurboVPN CoralCobra 一阶段极简 4 权限投放器（零无障碍 + 冒用莫斯科 MAPS.ME 证书实样）]]（`8292c7ee91ac` · `Android` · 本地实样已落盘）
- [[samples/[sample] Android16_SDK36_TurboVPN_ZeroVpnService_ZeroLauncher_9DEX_202612_d0dd92b2|Android 16（SDK 36）2026-12 伪装 TurboVPN（零 VpnService 却申请 36 权限无障碍+录屏 + 零图标实样）]]（`d0dd92b217a8`，`Android`，永久落盘验证）
