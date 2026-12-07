---
title: "[事件] Apple官方DNSSettings描述文件规范揭示支持手动安装的.mobileconfig劫持macOS与iOS全局Wi-Fi及蜂窝加密DNS解析面"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-140B"
ui_self_check: "Apple官方DNSSettings规范明确标注Allow manual install（覆盖macOS/iOS/visionOS），且特别指出手动安装时该配置将同时接管Wi-Fi与蜂窝网络DNS（作用范围甚至大于MDM仅限受管Wi-Fi），易被恶意.mobileconfig滥用实施全网DNS钓鱼重定向。"
---

# [事件] Apple官方DNSSettings描述文件规范揭示支持手动安装的.mobileconfig劫持macOS与iOS全局Wi-Fi及蜂窝加密DNS解析面

## 0. §四.4 界面诱骗一句话自检
> Apple官方DNSSettings规范明确标注Allow manual install（覆盖macOS/iOS/visionOS），且特别指出手动安装时该配置将同时接管Wi-Fi与蜂窝网络DNS（作用范围甚至大于MDM仅限受管Wi-Fi），易被恶意.mobileconfig滥用实施全网DNS钓鱼重定向。

## 1. 事件摘要与核心载体
Apple Developer官方设备管理规范《DNSSettings》披露了加密DNS配置描述文件的关键生效差异：当通过企业MDM下发时该配置仅作用于受管Wi-Fi网络，但若由用户在macOS或iOS上手动安装（Allow manual install: iOS, macOS, visionOS），该加密DNS配置将同时接管Wi-Fi与蜂窝移动网络，并支持经OnDemandRulesElement按域名列表定向劫持DNS查询；黑产常将其伪装为“免费去广告/隐私加密DNS配置文件”诱导受害者手动安装，进而将网银、交易所或软件更新域名静默解析至钓鱼服务器。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者以“免费隐私加密DNS/全网去广告配置”话术诱导macOS或iOS用户下载恶意DNSSettings .mobileconfig文件 → 2. 受害者在系统设置中手动批准安装该描述文件 → 3. 因手动安装同时接管Wi-Fi与蜂窝网络，设备所有或特定目标域名（OnDemandRules）DNS解析被静默导向攻击者控制的DoH/DoT服务器 → 4. 攻击者借DNS投毒将合法金融或更新域名无缝重定向至高仿钓鱼站

## 3. 权威披露核心信号与界面诱骗机制
> Apple官方DNSSettings规范确认该描述文件支持macOS/iOS手动安装，且手动安装生效面同时覆盖Wi-Fi与蜂窝网络，构成“免费去广告DNS”诱导劫持的高危载体。

## 4. 3B Agent 端侧防御与检测要点
端侧SG与3B Agent在用户下载或安装外部.mobileconfig时应对包含DNSSettings并指向非知名公共DNS服务商的加密DNS配置弹出高危劫持警告。

## 5. 权威一手信源
- [DNSSettings | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/dnssettings)
