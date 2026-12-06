---
title: "[事件] RemControl银行木马伪装TVTap影视应用建本地VpnService空路由阻断Play Protect并逐机生成唯一证书注入AI钓鱼层案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲、中东与加拿大"
date: "2026-10"
hop: "Hop-103A"
ui_self_check: "受害者点击恶意广告进入高仿Google Play页面下载伪装热门IPTV应用TVTap的投放器并批准建立本地VPN后，该VPN专门将Google Play Protect流量黑洞丢弃，并在本机生成独一无二的签名证书安装二阶段无障碍木马，弹出混有未删减AI聊天机器人回复的网银钓鱼页。"
---

# [事件] RemControl银行木马伪装TVTap影视应用建本地VpnService空路由阻断Play Protect并逐机生成唯一证书注入AI钓鱼层案

## 0. §四.4 界面诱骗一句话自检
> 受害者点击恶意广告进入高仿Google Play页面下载伪装热门IPTV应用TVTap的投放器并批准建立本地VPN后，该VPN专门将Google Play Protect流量黑洞丢弃，并在本机生成独一无二的签名证书安装二阶段无障碍木马，弹出混有未删减AI聊天机器人回复的网银钓鱼页。

## 1. 事件摘要与核心载体
Group-IB、Broadcom（Symantec）与Zimperium联合披露针对欧洲、中东和加拿大零售银行客户的MaaS银行远控木马`RemControl`完整九步攻击链：恶意广告将受害者导向高仿Google Play商店下载伪装知名流媒体软件`TVTap`的Dropper APK；投放器启动后首先诱导用户批准建立本地`VpnService`，利用本地VPN将发往`Google Play Protect`云端验包服务器的请求全部空路由黑洞阻断（Null-route），随后在受害者手机本地动态生成单机唯一的数字证书对二阶段载荷重新签名并引导安装；激活无障碍服务后经Telegram加密死信箱解析C2，实时串流屏幕并注入由大模型辅助生成的网银覆盖层（取证人员甚至在在野钓鱼层源码中发现了未删干净的AI聊天机器人对话回复文本）。

## 2. 端侧交互行为链（4 阶段）
1. 恶意广告引流至高仿Google Play页面，诱导用户下载安装伪装热门IPTV播放器`TVTap`的首阶段Dropper → 2. 诱导批准开启本地`VpnService`建立流量黑洞，精准空路由（Null-route）屏蔽Google Play Protect云端安全校验通信 → 3. 在端侧本地动态生成每次安装唯一的签名证书对二阶段包现场重签名安装，规避静态证书黑名单 → 4. 诱导授予无障碍服务权限，开启实时屏幕流并向目标网银注入含AI生成痕迹的凭据窃取覆盖层

## 3. 权威披露原话与界面诱骗信号
> Broadcom与Zimperium分析报告拆解指出，伪装成TVTap的RemControl投放器利用本地VPN服务空路由阻断Google Play Protect通信，并在设备端生成唯一签名证书安装二阶段载荷，进而滥用无障碍服务串流屏幕并注入带有未删减AI生成响应的网银钓鱼覆盖层。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR层将“侧载媒体播放器申请`BIND_VPN_SERVICE`且路由/DNS规则定向阻断Google Play Protect安全域名 + 本地动态生成X.509自签证书调用`PackageInstaller`”列为最高等级拆盾阻断信号。

## 5. 权威一手信源
- [RemControl Android Banking Malware: Local VPN Null-Routing Google Play Protect & Per-Install Certificate Signing - Broadcom Security Center](https://www.broadcom.com/support/security-center/protection-bulletin/remcontrol-android-banking-malware)
- [RemControl Expands Android Banking Fraud Capabilities - Zimperium](https://zimperium.com/blog/mobile-threat-watch/remcontrol-expands-android-banking-fraud-capabilities)
