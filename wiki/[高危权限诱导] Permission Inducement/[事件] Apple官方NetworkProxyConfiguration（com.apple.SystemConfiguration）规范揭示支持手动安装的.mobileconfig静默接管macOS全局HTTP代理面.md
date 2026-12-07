---
title: "[事件] Apple官方NetworkProxyConfiguration（com.apple.SystemConfiguration）规范揭示支持手动安装的.mobileconfig静默接管macOS全局HTTP代理面"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-138B"
ui_self_check: "Apple官方com.apple.SystemConfiguration描述文件规范明确标注Allow manual install: macOS，无需企业监督或MDM即可由恶意.mobileconfig手动安装后将全机HTTP/HTTPS流量静默导向攻击者代理服务器。"
---

# [事件] Apple官方NetworkProxyConfiguration（com.apple.SystemConfiguration）规范揭示支持手动安装的.mobileconfig静默接管macOS全局HTTP代理面

## 0. §四.4 界面诱骗一句话自检
> Apple官方com.apple.SystemConfiguration描述文件规范明确标注Allow manual install: macOS，无需企业监督或MDM即可由恶意.mobileconfig手动安装后将全机HTTP/HTTPS流量静默导向攻击者代理服务器。

## 1. 事件摘要与核心载体
Apple Developer官方设备管理规范《NetworkProxyConfiguration》（PayloadType: com.apple.SystemConfiguration，macOS 10.7+）明确该设备通道代理配置描述文件支持直接在macOS上手动安装（Allow manual install: macOS，不要求Supervision或User-Approved MDM）：XML配置中仅需设置HTTPEnable=1并填入攻击者控制的HTTPProxy与HTTPPort即可接管整机网络代理；在野钓鱼与灰产常将其伪装为“免费加速器/校园网配置/企业办公接入”描述文件，配合CertificateRoot根证书诱导个人Mac用户双击安装，从而在不落地任何二进制木马的前提下全程截获明文及HTTPS流量。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者构造PayloadType为com.apple.SystemConfiguration的.mobileconfig文件，将HTTPProxy指向恶意中继服务器 → 2. 伪装为“免费跨境加速/公共Wi-Fi安全配置文件”诱导macOS用户下载并双击打开 → 3. 因规范允许macOS手动安装，受害者在系统设置“描述文件”输入管理员口令即可一键生效 → 4. 整机浏览器与客户端流量静默改道攻击者代理节点，叠加恶意根证书即完成全流量凭据窃听

## 3. 权威披露核心信号与界面诱骗机制
> Apple官方NetworkProxyConfiguration规范确认com.apple.SystemConfiguration支持macOS手动安装，无需MDM即可借.mobileconfig接管整机HTTP代理。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应静态扫描下载目录中的.mobileconfig文件，一旦发现包含com.apple.SystemConfiguration代理重定向至非内网/非白名单域名且伴随根证书安装即强阻断。

## 5. 权威一手信源
- [NetworkProxyConfiguration (com.apple.SystemConfiguration) | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/networkproxyconfiguration)
