---
title: "[事件] Oko VPN等二十八款商店免费加速器诱导批准VpnService连接请求将安卓手机劫持为住宅代理节点"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-04"
hop: "Hop-81A"
ui_self_check: "受害者在商店下载的免费加速器主界面点击一键连接开关后，在系统弹出的网络连接请求确认框中被免费匿名加速话术诱导批准VpnService隧道权限。"
---

# [事件] Oko VPN等二十八款商店免费加速器诱导批准VpnService连接请求将安卓手机劫持为住宅代理节点

## 0. §四.4 界面诱骗一句话自检
> 受害者在商店下载的免费加速器主界面点击一键连接开关后，在系统弹出的网络连接请求确认框中被免费匿名加速话术诱导批准VpnService隧道权限。

## 1. 事件摘要与核心载体
黑产将嵌有PROXYLIB代理库的Oko VPN等免费加速器上架商店，诱导点击VpnService连接请求弹窗，把手机变为住宅代理节点实施欺诈。

## 2. 端侧交互行为链（4 阶段）
1. 官方应用商店上架伪装免费高速无日志加速器的安卓应用 → 2. 主界面诱导点击连接按钮批准系统VpnService网络连接请求确认框 → 3. 借助前台服务与开机自启权限加载底层代理动态库注册远控心跳 → 4. 暗中转发外部黑产的流媒体广告欺诈与撞库请求流量

## 3. 权威披露原话与界面诱骗信号
> The researchers at HUMAN found 28 apps on Google Play that turned unsuspecting Android devices into proxies for criminals. 17 of the apps were free VPNs.

## 4. 3B Agent 端侧防御与检测要点
监测免费加速应用建立VpnService隧道期间异常开放反向长连接转发外部第三方流量的行为。

## 5. 权威一手信源
- [Free VPN apps turn Android phones into criminal proxies - Malwarebytes](https://www.malwarebytes.com/blog/news/2024/04/free-vpn-apps-turn-android-phones-into-criminal-proxies)
- [How using free VPNs could land you in a botnet - Kaspersky](https://www.kaspersky.com/blog/what-is-wrong-with-free-vpn-services/51721/)
- [Satori Threat Intelligence Alert: PROXYLIB and LumiApps Transform Mobile Devices into Proxy Nodes - HUMAN Security](https://www.humansecurity.com/learn/blog/satori-threat-intelligence-alert-proxylib-and-lumiapps-transform-mobile-devices-into-proxy-nodes/)
