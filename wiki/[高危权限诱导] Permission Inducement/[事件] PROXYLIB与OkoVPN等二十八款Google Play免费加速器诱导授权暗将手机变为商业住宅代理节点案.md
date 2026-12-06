---
title: "[事件] PROXYLIB与OkoVPN等二十八款Google Play免费加速器诱导授权暗将手机变为商业住宅代理节点案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-03"
hop: "Hop-91A"
ui_self_check: "用户从Google Play下载Oko VPN等二十八款免费VPN或实用工具启用连接后，内置Go语言原生库在1334端口维持双向代理通道将个人手机流量带宽出售给商业住宅代理平台。"
---

# [事件] PROXYLIB与OkoVPN等二十八款Google Play免费加速器诱导授权暗将手机变为商业住宅代理节点案

## 0. §四.4 界面诱骗一句话自检
> 用户从Google Play下载Oko VPN等二十八款免费VPN或实用工具启用连接后，内置Go语言原生库在1334端口维持双向代理通道将个人手机流量带宽出售给商业住宅代理平台。

## 1. 事件摘要与核心载体
HUMAN Security旗下Satori威胁情报团队揭露代号PROXYLIB的大规模移动代理劫持行动：包括Oko VPN（com.okovpn.app）在内的28款上架Google Play的免费VPN与工具应用，诱导用户安装并批准网络与隧道权限后，调用Go语言编写的proxylib原生库连接C2在1334端口建立双向转发套接字，在机主毫不知情下将手机注册进Asocks商业住宅代理网络供黑产实施撞库、广告欺诈与交易滥用。

## 2. 端侧交互行为链（4 阶段）
1. 在Google Play上架Oko VPN等28款主打免费高速访问的虚拟专网与修改版工具引流下载 → 2. 用户打开应用点击连接授予网络与隧道权限正常浏览内容而无明显异常感知 → 3. 后台加载Golang原生库调用Proxylib.startServer向C2注册并在1334端口维持双向Socket → 4. 将受害者真实家庭移动IP桥接至Asocks住宅代理市场中继撞库盗号与流媒体广告刷量流量

## 3. 权威披露原话与界面诱骗信号
> HUMAN's Satori Threat Intelligence team identified 28 apps on the Google Play Store including Oko VPN embedding the Golang PROXYLIB library, transforming the user's device into a residential proxy node sold via Asocks without their knowledge.

## 4. 3B Agent 端侧防御与检测要点
通过SG静态扫描识别APK内嵌Golang代理转发库特征（如Proxylib.startServer），并由HSDR拦截客户端在后台维持非用户主动发起的入站商业代理中继会话。

## 5. 权威一手信源
- [Satori Threat Intelligence Alert: PROXYLIB and LumiApps Transform Mobile Devices into Proxy Nodes](https://www.humansecurity.com/learn/blog/satori-threat-intelligence-alert-proxylib-and-lumiapps-transform-mobile-devices-into-proxy-nodes/)
