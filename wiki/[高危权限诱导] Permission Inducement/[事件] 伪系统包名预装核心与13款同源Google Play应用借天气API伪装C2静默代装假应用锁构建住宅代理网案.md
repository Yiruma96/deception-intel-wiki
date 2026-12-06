---
title: "[事件] 伪系统包名预装核心与13款同源Google Play应用借天气API伪装C2静默代装假应用锁构建住宅代理网案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球Google Play与廉价安卓终端供应链"
date: "2026-10"
hop: "Hop-107A"
ui_self_check: "受害者手机里多出伪装系统组件的隐藏包或从Google Play下载了13款看似独立的工具及应用锁（AppLock）软件，后台均暗连伪装成正常“天气查询API”的C2服务器，在遮蔽Play Protect的同时将手机变为点击欺诈与住宅代理节点。"
---

# [事件] 伪系统包名预装核心与13款同源Google Play应用借天气API伪装C2静默代装假应用锁构建住宅代理网案

## 0. §四.4 界面诱骗一句话自检
> 受害者手机里多出伪装系统组件的隐藏包或从Google Play下载了13款看似独立的工具及应用锁（AppLock）软件，后台均暗连伪装成正常“天气查询API”的C2服务器，在遮蔽Play Protect的同时将手机变为点击欺诈与住宅代理节点。

## 1. 事件摘要与核心载体
Gurucul威胁研究团队梳理披露了一起利用“预装特权使能器 + 13款Google Play上架同源应用 + 伪装天气API的C2信道”构建的多层信任欺诈与住宅代理网络：底层攻击核心伪装成`com.android.system.lite`等系统组件名称，专职在每次静默安装配套变现包前后致盲Google Play Protect并自动赋予权限（自身不挂载任何广告计费单元以逃避广告联盟封杀）；更值得警惕的是，研究人员在官方Google Play商店内同步发现了分属至少2个开发者账号、使用**13张独立数字签名证书**发布的13款在架应用（涵盖伪装隐私保护工具`AppLock`等品类），全部与同一批**伪装成合法天气预报API（Weather API）**的C2基础设施通信，协同执行广告点击欺诈并将受感染Android手机编入商业住宅代理僵尸网络。

## 2. 端侧交互行为链（4 阶段）
1. 在供应链端植入伪系统包名特权使能器（致盲Play Protect并静默代授权限），并在Google Play用13张独立证书上架同源伪装工具与假`AppLock`应用 → 2. 普通用户出于应用加锁等隐私保护需求从商店下载安装假`AppLock`并授予后台运行与覆盖权限 → 3. 应用启动后向外观完全酷似正常第三方天气查询接口（Weather API）的隐蔽C2端点拉取动态欺诈与代理配置 → 4. 无图标代理模块与前台掩护包分工协作，一边伪造广告交互计费事件，一边开放本机网络出口充当住宅代理节点

## 3. 权威披露原话与界面诱骗信号
> Gurucul新兴威胁深度报告指出，该行动不仅利用伪系统包名静默安装伪装AppLock应用并致盲Play Protect，还在Google Play上架13款使用不同证书签名的关联应用，统一连接伪装成天气API的C2服务器将受感染手机转化为住宅代理节点。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG + HSDR层穿透单包签名隔离开展跨应用C2协议结构聚类：重点识别非气象类应用（如应用锁、手电筒、文件管理）高频请求伪装成Weather JSON格式却返回加密配置载荷的隐蔽信道，并阻断无桌面图标后台包开放代理转发套接字。

## 5. 权威一手信源
- [When Trust Becomes the Attack Surface: Fake AppLock Payloads, 13 Google Play Apps & Weather-API C2 Residential Proxy Network - Gurucul](https://gurucul.com/blog/when-trust-becomes-the-attack-surface-inside-15-emerging-cyber-threats/)
