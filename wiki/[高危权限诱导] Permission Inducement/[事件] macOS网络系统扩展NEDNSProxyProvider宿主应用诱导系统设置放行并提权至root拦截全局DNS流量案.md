---
title: "[事件] macOS网络系统扩展NEDNSProxyProvider宿主应用诱导系统设置放行并提权至root拦截全局DNS流量案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-10"
hop: "Hop-99B"
ui_self_check: "Mac用户运行一款带有开发者签名的伪装网络优化或广告拦截应用，按弹窗指引进入“系统设置 → 隐私与安全性 / 网络扩展”点击允许加载系统扩展与DNS代理配置后，应用内嵌扩展被系统复制到受保护目录直接以root特权运行并截获篡改整机全部DNS查询。"
---

# [事件] macOS网络系统扩展NEDNSProxyProvider宿主应用诱导系统设置放行并提权至root拦截全局DNS流量案

## 0. §四.4 界面诱骗一句话自检
> Mac用户运行一款带有开发者签名的伪装网络优化或广告拦截应用，按弹窗指引进入“系统设置 → 隐私与安全性 / 网络扩展”点击允许加载系统扩展与DNS代理配置后，应用内嵌扩展被系统复制到受保护目录直接以root特权运行并截获篡改整机全部DNS查询。

## 1. 事件摘要与核心载体
Objective-See（Patrick Wardle《The Art of Mac Malware》与网络框架研究）联合SentinelOne对macOS取代传统内核扩展（Kext）的`SystemExtensions`与`NetworkExtension`（如`NEDNSProxyProvider`）框架安全边界展开剖析：任何将网络系统扩展封装于宿主应用`Contents/Library/SystemExtensions/`内并通过基础公证的伪装工具，一旦诱导用户在启动时的“系统扩展已被阻止”提示中前往系统设置点击“允许”并批准添加DNS代理配置，macOS系统守护进程便会将该扩展复制至`/Library/SystemExtensions/<UUID>/`直接以`root`最高权限常驻拉起，自动回调`handleNewFlow:`接管整机所有进程发出的每一个本地DNS数据报——攻击者既能全量监控浏览隐私，又能将任意网银或更新域名解析定向投毒至钓鱼IP。

## 2. 端侧交互行为链（4 阶段）
1. 将恶意或越权`NEDNSProxyProvider`系统扩展内嵌于伪装广告屏蔽、网络测速或游戏加速的宿主`.app`捆绑包分发 → 2. 首次运行调用激活请求，弹出向导图指引用户进入系统设置“隐私与安全性”点击允许系统扩展并确认添加DNS代理配置 → 3. macOS验证宿主挂载请求后将扩展复制进`/Library/SystemExtensions/<UUID>/`并以`root`用户特权常驻启动 → 4. 底层自动触发`handleNewFlow:`拦截全机所有应用的出站DNS请求流，静默上报访问轨迹或按指令篡改特定金融域名解析结果

## 3. 权威披露原话与界面诱骗信号
> Objective-See与SentinelOne针对macOS SystemExtensions网络框架的分析指出，内嵌于宿主应用包内的NEDNSProxyProvider扩展一旦诱导用户在系统设置中批准激活，即会被macOS复制至/Library/SystemExtensions/目录以root特权常驻执行，通过handleNewFlow回调拦截并转发本机全部DNS流量。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG + HSDR层审计新注册`/Library/SystemExtensions/`中实现`NEDNSProxyProvider`或`NEAppProxyProvider`的宿主应用信誉，监测其`handleNewFlow:`是否将本地DNS数据报转发至非标准端口或未公开的私有解析器IP。

## 5. 权威一手信源
- [Leveraging macOS's Networking Frameworks: SystemExtensions & NEDNSProxyProvider Flow Interception - Objective-See](https://objective-see.org/downloads/oftw/v1/OFTW_v1_pWardle.pdf)
- [The Art of Mac Malware Vol.2 Ch.13: Root Execution of Activated Network SystemExtensions - TAOMM](https://taomm.org/vol2/pdfs/CH%2013%20DNS%20Monitor.pdf)
- [Goodbye Kexts, Hello SystemExtensions: Security Implications on macOS - SentinelOne](https://www.sentinelone.com/blog/7-big-security-surprises-coming-to-macos-10-15-catalina/)
