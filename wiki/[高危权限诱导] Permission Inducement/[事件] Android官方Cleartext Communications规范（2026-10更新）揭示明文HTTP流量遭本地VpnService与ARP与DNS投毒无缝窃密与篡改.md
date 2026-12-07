---
title: "[事件] Android官方Cleartext Communications规范（2026-10更新）揭示明文HTTP流量遭本地VpnService与ARP与DNS投毒无缝窃密与篡改"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-140A"
ui_self_check: "2026年10月更新的Android明文通信风险规范指出，凡允许HTTP明文传输的应用不仅在本地VpnService代理或公共Wi-Fi下直接暴露口令与信用卡号，还可被ARP/DNS投毒篡改响应诱导恶意行为。"
---

# [事件] Android官方Cleartext Communications规范（2026-10更新）揭示明文HTTP流量遭本地VpnService与ARP与DNS投毒无缝窃密与篡改

## 0. §四.4 界面诱骗一句话自检
> 2026年10月更新的Android明文通信风险规范指出，凡允许HTTP明文传输的应用不仅在本地VpnService代理或公共Wi-Fi下直接暴露口令与信用卡号，还可被ARP/DNS投毒篡改响应诱导恶意行为。

## 1. 事件摘要与核心载体
Android Developers于2026年10月23日更新《Cleartext communications》（归属OWASP MASVS-NETWORK），明确无论传输内容是否直接包含密码或信用卡号，明文通信均构成高危端侧风险：在攻击者通过伪装“免费VPN/加速器”诱导用户批准本地VpnService通道，或在公共Wi-Fi实施ARP/DNS投毒的场景下，明文流量不仅会被直接嗅探窃取账号密码、支付卡号与私信，其返回内容还可被在线篡改注入钓鱼弹窗或恶意下载链接，彻底操控受害应用的端侧表现。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者借免费VPN应用诱导用户授予本地VpnService全机流量接管权，或在公共网络实施ARP/DNS投毒 → 2. 监听本机仍开启android:usesCleartextTraffic=true或低目标API的明文HTTP应用流量 → 3. 直接截获明文传输的口令与信用卡号，或篡改明文下发的配置与HTML响应注入钓鱼诱导界面 → 4. 无需破解TLS或诱导安装根证书即完成凭据窃取与行为操控

## 3. 权威披露核心信号与界面诱骗机制
> Android 2026年10月明文通信规范强调任何明文网络流量均易被监听窃取口令卡号，并可借ARP/DNS投毒篡改响应操控应用行为。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应在静态审查中拦截非必要开启usesCleartextTraffic=true的应用，HSDR需对本地VpnService篡改明文HTTP响应注入脚本或APK下载链接的行为实时阻断。

## 5. 权威一手信源
- [Cleartext communications | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/cleartext-communications)
