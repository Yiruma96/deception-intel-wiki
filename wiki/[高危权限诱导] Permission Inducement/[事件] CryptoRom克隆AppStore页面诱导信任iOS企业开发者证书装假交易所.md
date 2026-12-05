---
title: "[事件] CryptoRom克隆AppStore页面诱导信任iOS企业开发者证书装假交易所"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-52B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧美/亚太"
date: "2021-10"
ui_self_check: "受害者在Safari访问的高仿苹果App Store网页与iOS“设置→通用→VPN与设备管理”界面中，被图文向导诱导下载安装企业级MDM描述文件并手动点击“信任”未知企业证书，装入假Bitfinex应用被骗充币。"
tags:
  - "Hop-52B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] CryptoRom克隆AppStore页面诱导信任iOS企业开发者证书装假交易所

## 0. §四.4 界面诱骗一句话自检
> 受害者在Safari访问的高仿苹果App Store网页与iOS“设置→通用→VPN与设备管理”界面中，被图文向导诱导下载安装企业级MDM描述文件并手动点击“信任”未知企业证书，装入假Bitfinex应用被骗充币。

## 1. 事件摘要与核心载体
Sophos 披露跨国杀猪盘 CryptoRom 针对 iPhone 用户的界面绕过链（单收款地址敛财近 140 万美元）：交友引流至高仿 Apple App Store 网页，下发滥用企业开发者证书签名的 MDM 描述文件，图文引导用户进系统设置点击“信任”未知企业签名主体后侧载假交易客户端锁死提现。

## 2. 端侧交互行为链（4 阶段）
1. 交友软件建立信任后发送高仿 Apple App Store 视觉风格的下载页 → 2. 点击下载触发安装企业开发者证书签名的 MDM 配置描述文件 → 3. 网页分步图文引导进入 iOS 设备管理菜单手动点击“信任”未知企业证书 → 4. 侧载假冒 Bitfinex 客户端伪造盈利诱骗充币并以缴税弹窗锁死提现。

## 3. 权威披露原话与界面诱骗信号
> Instead of a normal ad hoc profile, it is an MDM provisioning profile signed with an Enterprise certificate that is downloaded. The user is asked to trust the profile.

## 4. 3B Agent 端侧防御与检测要点
移动端识别外部网页仿冒 App Store 却触发 `.mobileconfig` 或 `itms-services://` 下载的行为，在进入设备管理信任陌生企业证书前弹出金融欺诈高危预警。

## 5. 权威一手信源
- [Sophos: CryptoRom Fake iOS Cryptocurrency Apps](https://www.sophos.com/en-us/blog/cryptorom-fake-ios-cryptocurrency-apps)
