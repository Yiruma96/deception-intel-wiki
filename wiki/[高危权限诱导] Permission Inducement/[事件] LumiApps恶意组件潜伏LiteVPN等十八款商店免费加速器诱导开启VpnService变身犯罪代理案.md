---
title: "[事件] LumiApps恶意组件潜伏LiteVPN等十八款商店免费加速器诱导开启VpnService变身犯罪代理案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-07"
hop: "Hop-87A"
ui_self_check: "受害者从Google Play安装Lite VPN或FastFly VPN等免费加速与个性键盘应用，点击连接批准系统VpnService弹窗后终端在后台加载隐藏网页并沦为商业代理服务器。"
---

# [事件] LumiApps恶意组件潜伏LiteVPN等十八款商店免费加速器诱导开启VpnService变身犯罪代理案

## 0. §四.4 界面诱骗一句话自检
> 受害者从Google Play安装Lite VPN或FastFly VPN等免费加速与个性键盘应用，点击连接批准系统VpnService弹窗后终端在后台加载隐藏网页并沦为商业代理服务器。

## 1. 事件摘要与核心载体
卡巴斯基披露Lite VPN、Byte Blade VPN、FastFly VPN与Run VPN等十余款上架Google Play的免费虚拟专网及输入法应用嵌入恶意变现SDK LumiApps，前台以一键免费加速诱导用户批准VpnService网络权限，后台隐蔽渲染不可见页面并将受害者智能手机转换为向网络犯罪分子售卖的住宅代理出口节点。

## 2. 端侧交互行为链（4 阶段）
1. 官方应用商店分发Lite VPN与FastFly VPN等十余款嵌入LumiApps组件的免费加速器 → 2. 主界面展示免费连接开关诱导用户点击确认Android系统VpnService连接请求 → 3. 后台启动隐藏页面渲染与反向代理服务接管终端网络出口 → 4. 将受感染手机住宅IP汇入地下商业代理池供外部黑客转发匿名攻击流量

## 3. 权威披露原话与界面诱骗信号
> More recent versions employed an SDK called LumiApps, offering developers monetization by showing hidden pages on the device, but in reality turning devices with the infected free VPN apps into proxy servers sold to cybercriminals.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR + page-tagger对免费加速器批准VpnService后派生隐藏WebView与反向SOCKS代理监听端口的行为实施端侧实时阻断。

## 5. 权威一手信源
- [How using free VPNs could land you in a botnet: LumiApps SDK analysis](https://www.kaspersky.com/blog/what-is-wrong-with-free-vpn-services/51721/)
