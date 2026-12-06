---
title: "[事件] 伪装iOS风格来电定位拨号器诱导交出默认拨号器访问权与银行木马仿人类打字节奏对抗行为风控双面剖析案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-11"
hop: "Hop-111A"
ui_self_check: "标榜“iOS高颜值来电界面与号码实时定位追踪”的安卓应用诱导用户授予默认拨号器访问权（Default Dialer Access）以接管全量通话与位置；同时新一代银行木马在拿到控制权后刻意模仿人类真实打字节奏骗过网银风控。"
---

# [事件] 伪装iOS风格来电定位拨号器诱导交出默认拨号器访问权与银行木马仿人类打字节奏对抗行为风控双面剖析案

## 0. §四.4 界面诱骗一句话自检
> 标榜“iOS高颜值来电界面与号码实时定位追踪”的安卓应用诱导用户授予默认拨号器访问权（Default Dialer Access）以接管全量通话与位置；同时新一代银行木马在拿到控制权后刻意模仿人类真实打字节奏骗过网银风控。

## 1. 事件摘要与核心载体
综合 Google Play 上以“高仿 iOS 拨号界面、号码归属地追踪与亲友实时定位”为卖点诱导授予**默认拨号器访问权（`Default Dialer Access`）**的典型过度索权应用范式，以及 Promon 于 2026 年 11 月针对 `Herodotus` 等新一代安卓银行木马“仿人类打字时序规避行为生物特征检测（When Banking Malware Types Like a Human）”的深度剖析，勾勒出端侧金融防线面临的“入口过度授角色 + 执行端拟人化隐匿”双重挑战。一方面，大量免费美化拨号与定位工具通过诱导接管 `ROLE_DIALER` 默认拨号角色获取全量通话日志、联系人与实时来电屏控权；另一方面，现代设备接管（DTO）木马在夺取无障碍/默认角色后，不再以毫秒级瞬时粘贴触发银行反欺诈引擎，而是刻意注入随机人类击键间隔，迫使金融应用必须在端侧部署独立视角的应用内运行时自保护以识别真实会话是否已被恶意控制。

## 2. 端侧交互行为链（4 阶段）
1. **L0 精美界面美化或号码定位刚需诱饵**：以“一键拥有 iOS 同款拨号屏/免费查陌生来电 GPS 位置”吸引用户下载并启动应用。
2. **L1 诱导切换默认拨号器与全量通讯录授权**：弹出系统 `Default Dialer` 角色切换窗，要求取代系统原生电话应用并放行通讯录、通话记录与精确定位。
3. **L3 默认角色深度驻留与拟人化输入伪装**：接管来去电界面后可随时拦截/伪造来电显示；而在银行木马场景下，攻击者借助随机化人类打字节奏（如 `Herodotus` 模式）逐字模拟输入绕过银行后端行为风控。
4. **L4 通讯隐私收割与低感知设备端欺诈**：持续上传通话人脉图谱或在不触发反欺诈拦截的前提下完成大额网银操作。

## 3. 权威披露原话与界面诱骗信号
> 行业防御研究强调，从诱导交出默认拨号器控制权到木马刻意模仿人类打字节奏绕过云端风控，攻击链已全面向端侧界面与交互细节深处演进，唯有结合端侧角色审计与应用内生会话保护方能识破。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：标记号称“定位/美化/防骚扰”却申请取代 `ROLE_DIALER` 默认拨号角色且内含高频数据回传或随机延迟输入注入函数的敏感包。
- **page-tagger（页面打标）**：在非主流厂商/非运营商拨号器请求系统 `ROLE_DIALER` 切换时弹出“取代系统电话将允许该应用完全控制全部来电与通话记录”强提示。
- **HSDR + 3B Agent**：结合击键触控压力/面积/来源标记（区分硬件触摸屏真实物理点击与无障碍软件注入事件）破解拟人化延时打字规避。

## 5. 权威一手信源
- [Mobile Fraud Detection: When Android Banking Malware Types Like a Human to Evade Behavioral Checks - Promon](https://promon.io/security-news/mobile-fraud-detection-when-banking-malware-types-like-a-human)
- [Default Dialer Access Inducement Pattern in 'iOS Dialer & Mobile Number Tracker' Utility Apps - Google Play](https://play.google.com/store/apps/details?id=com.bittoo.callerposition)
