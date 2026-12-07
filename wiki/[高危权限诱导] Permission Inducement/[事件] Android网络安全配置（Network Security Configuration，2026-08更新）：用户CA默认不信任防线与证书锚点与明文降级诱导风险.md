---
title: "[事件] Android网络安全配置（Network Security Configuration，2026-08更新）：用户CA默认不信任防线与证书锚点与明文降级诱导风险"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-08"
hop: "Hop-143A"
ui_self_check: "2026年8月更新的Android网络安全配置规范确认API 24+应用默认仅信任系统预置CA而拒信用户手动安装CA，但若恶意或配置不当应用显式开启用户CA信任或允许明文流量，将直接放大诱导安装恶意根证书与本地VPN中间人窃密的危害面。"
---

# [事件] Android网络安全配置（Network Security Configuration，2026-08更新）：用户CA默认不信任防线与证书锚点与明文降级诱导风险

## 0. §四.4 界面诱骗一句话自检
> 2026年8月更新的Android网络安全配置规范确认API 24+应用默认仅信任系统预置CA而拒信用户手动安装CA，但若恶意或配置不当应用显式开启用户CA信任或允许明文流量，将直接放大诱导安装恶意根证书与本地VPN中间人窃密的危害面。

## 1. 事件摘要与核心载体
Android Developers官方《Network security configuration》（2026年8月28日更新）规范了应用通过XML声明自定义信任锚点（Custom trust anchors）、调试覆写（Debug-only overrides）、明文流量禁用（Cleartext opt-out）、证书透明度（Certificate Transparency）与证书锁定（Certificate pinning）的安全基线。规范明确自Android 7.0（API 24）起，应用默认仅信任系统预置CA而不再信任用户手动添加的CA证书，显著压缩了传统“诱导受害者安装恶意根证书+挂代理”对高版本网银App的HTTPS中间人劫持面；但若应用显式配置信任user CA、遗留低API目标或开放明文HTTP，攻击者仍可通过诱导安装描述证书叠加本地VpnService实施凭据截获。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过假客服/假企业Wi-Fi认证页诱导受害者在Android系统设置中安装自签CA证书，并配合本地VPN或代理劫持整机HTTPS流量 → 2. 遵循Android 7.0+默认Network Security Configuration的金融App自动拒绝信任用户添加CA，阻断常规MITM解密 → 3. 攻击者随即转向寻找显式配置trust-anchors含user CA、未禁用cleartext或弱校验WebView SSL错误的衍生应用/套壳金融页，或直接改走无障碍/录屏界面窃取 → 4. 端侧防线需监控“诱导安装用户CA证书+启动VPN/代理”的复合链条并审计App异常放宽user CA信任

## 3. 权威披露核心信号与界面诱骗机制
> Android 2026年8月网络安全配置规范重申默认拒信用户安装CA，未显式放宽的应用可天然抵御诱导安装根证书类的HTTPS中间人劫持。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应在静态审计中识别非抓包调试类应用私自声明信任user CA或cleartextTrafficPermitted=true；HSDR需拦截引导用户前往“加密与凭据 > 安装证书”页面的社工诱导流程。

## 5. 权威一手信源
- [Network security configuration - Android Developers](https://developer.android.com/privacy-and-security/security-config)
