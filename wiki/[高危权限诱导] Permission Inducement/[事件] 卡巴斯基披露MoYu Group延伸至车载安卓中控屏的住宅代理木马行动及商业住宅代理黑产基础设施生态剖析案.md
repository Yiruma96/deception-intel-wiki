---
title: "[事件] 卡巴斯基披露MoYu Group延伸至车载安卓中控屏的住宅代理木马行动及商业住宅代理黑产基础设施生态剖析案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-08"
hop: "Hop-111A"
ui_self_check: "车主在车载安卓中控屏（Car Head Unit）下载安装第三方影音导航或免费工具应用后，木马静默接入关联BadBox与MoYu Group的控制面板，将联网汽车蜂窝流量变为PXYEDGE/ProxyForU商业住宅代理出口。"
---

# [事件] 卡巴斯基披露MoYu Group延伸至车载安卓中控屏的住宅代理木马行动及商业住宅代理黑产基础设施生态剖析案

## 0. §四.4 界面诱骗一句话自检
> 车主在车载安卓中控屏（Car Head Unit）下载安装第三方影音导航或免费工具应用后，木马静默接入关联BadBox与MoYu Group的控制面板，将联网汽车蜂窝流量变为PXYEDGE/ProxyForU商业住宅代理出口。

## 1. 事件摘要与核心载体
Kaspersky 于 2026 年 8 月披露一起首次将大规模住宅代理僵尸网络延伸至**车载安卓信息娱乐中控屏（Android Car Head Units）**的恶意行动，并将其基础设施关联至与 `BadBox` 僵尸网络同源的 `MoYu Group`——其管理面板页面代码与商业住宅代理平台 `PXYEDGE` 和 `ProxyForU` 共享嵌入 URL 资产。结合 Trend Micro 对住宅代理作为网络犯罪核心赋能设施的深度研究，揭示出黑产正突破智能手机边界，通过诱骗车主在缺乏 Play Protect 强管控的车机端侧载免费影音、导航破解包或固件预装后门，将移动中不断变换基站与精准地理位置的车载蜂窝网络纳入数百万级住宅 IP 池，供黑产用于绕过银行与企业 IT 反欺诈系统。

## 2. 端侧交互行为链（4 阶段）
1. **L0 车机第三方破解影音导航包诱装或供应链预埋**：车主在车机端寻找免费导航、去广告音乐或投屏工具，通过 U 盘或第三方市场侧载恶意 APK（或购入预装后门的后装车机）。
2. **L1 车机宽松权限模型下静默常驻联网**：利用车机安卓版本偏旧、后台限制宽松的特点自动保活并申请全天候后台网络权限。
3. **L3 注册接入PXYEDGE与ProxyForU商业代理池**：连接 `MoYu Group` 共享控制端，将车载 4G/5G 物联网卡或手机热点流量注册为商业住宅代理出口节点。
4. **L4 高信誉移动IP赋能金融撞库与反欺诈绕过**：外部犯罪买家租用该精准地理定位的真实移动 IP 实施银行撞库、虚假注册与凭据填充，规避风控拦截。

## 3. 权威披露原话与界面诱骗信号
> 卡巴斯基与趋势科技的研究共同敲响警钟：住宅代理黑产已从安卓手机与电视盒外溢至联网汽车中控屏，通过 PXYEDGE 与 ProxyForU 等通道将车主的真实移动网络变成绕过企业反欺诈的匿名跳板。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：在车机与 IoT 安卓应用市场接入针对 `PXYEDGE`、`ProxyForU`、`BadBox/vo1d` 代理模块与未知 Native 转发库的静态查杀。
- **page-tagger（页面打标）**：针对车机端第三方 U 盘侧载安装向导增加“非官方车机应用存在窃取车载流量充当非法代理风险”的显式警示。
- **HSDR + 3B Agent**：监测车机熄火休眠或无影音播放期间持续产生的异常上行代理转发流量及外连已知住宅代理控制域名并强制断网。

## 5. 权威一手信源
- [Kaspersky Discovers Malware Campaign Targeting Android Car Head Units Linked to MoYu Group, BadBox & PXYEDGE/ProxyForU - Kaspersky](https://www.kaspersky.com/about/press-releases/kaspersky-discovers-a-malware-campaign-targeting-car-head-units)
- [The Rise of Residential Proxies as a Cybercrime Enabler Bypassing Enterprise Anti-Fraud Systems - Trend Micro](https://www.trendmicro.com/vinfo/gb/security/news/cybercrime-and-digital-threats/the-rise-of-residential-proxies-and-its-impact-on-cyber-risk-exposure-management)
