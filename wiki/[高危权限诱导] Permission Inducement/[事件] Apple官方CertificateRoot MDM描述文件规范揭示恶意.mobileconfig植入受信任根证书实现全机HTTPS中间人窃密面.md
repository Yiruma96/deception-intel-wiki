---
title: "[事件] Apple官方CertificateRoot MDM描述文件规范揭示恶意.mobileconfig植入受信任根证书实现全机HTTPS中间人窃密面"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-137B"
ui_self_check: "Apple官方设备管理规范明确CertificateRoot描述文件（支持macOS 10.7+与iOS 4.0+）可直接配置系统级受信任根证书，一旦被恶意.mobileconfig社工诱导安装即可配合代理实现对全机HTTPS加密流量的无告警中间人解密。"
---

# [事件] Apple官方CertificateRoot MDM描述文件规范揭示恶意.mobileconfig植入受信任根证书实现全机HTTPS中间人窃密面

## 0. §四.4 界面诱骗一句话自检
> Apple官方设备管理规范明确CertificateRoot描述文件（支持macOS 10.7+与iOS 4.0+）可直接配置系统级受信任根证书，一旦被恶意.mobileconfig社工诱导安装即可配合代理实现对全机HTTPS加密流量的无告警中间人解密。

## 1. 事件摘要与核心载体
Apple Developer官方设备管理规范《CertificateRoot》定义了跨macOS（10.7+）与iOS（4.0+）的根证书配置描述文件Payload：在正常企业场景用于下发内部PKI根CA以支持内网TLS鉴权，但黑产长期将其与HTTP/VPN代理Payload捆绑打包进伪装“免费VPN/Wi-Fi安全证书/企业办公接入”的.mobileconfig文件中，诱导用户在系统设置输入管理员密码完成安装并手动信任根证书，从而在浏览器零证书告警的前提下对网银、邮箱与云端后台HTTPS流量实施全程中间人（MitM）解密窃密。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者将自签根CA证书封装进CertificateRoot Payload并与代理设置一同打包为伪装“网络加速/安全证书”的.mobileconfig → 2. 诱导macOS或iOS用户下载并前往系统设置“描述文件”输入管理员密码批准安装 → 3. 进一步引导用户在钥匙串访问或证书信任设置中将恶意根证书设为“始终信任” → 4. 攻击者配合代理节点无告警解密受害者全机HTTPS加密会话窃取账密与Cookie

## 3. 权威披露核心信号与界面诱骗机制
> Apple官方CertificateRoot规范定义跨macOS/iOS根证书配置Payload，与代理描述文件组合构成恶意.mobileconfig诱导全机HTTPS中间人窃密的核心载体。

## 4. 3B Agent 端侧防御与检测要点
端侧SG与3B Agent在用户下载或安装外部.mobileconfig时必须自动高亮检测CertificateRoot根证书载荷，严禁非受管个人终端信任未知组织签发的自定义根CA。

## 5. 权威一手信源
- [CertificateRoot | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/certificateroot)
