---
title: "[事件] DEFENSOR ID零敏感静态权限上架官方商店仅靠诱导开启无障碍服务窃取网银凭据与双因素口令"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "巴西与全球"
date: "2020-05"
hop: "Hop-81A"
ui_self_check: "受害者从官方应用商店安装仿冒银行反欺诈组件的DEFENSOR ID应用后，在首屏端到端加密防护提示引导下开启系统无障碍服务、悬浮窗与修改系统设置权限。"
---

# [事件] DEFENSOR ID零敏感静态权限上架官方商店仅靠诱导开启无障碍服务窃取网银凭据与双因素口令

## 0. §四.4 界面诱骗一句话自检
> 受害者从官方应用商店安装仿冒银行反欺诈组件的DEFENSOR ID应用后，在首屏端到端加密防护提示引导下开启系统无障碍服务、悬浮窗与修改系统设置权限。

## 1. 事件摘要与核心载体
银行木马DEFENSOR ID剥离敏感静态权限上架商店，伪装巴西银行安全组件，仅靠无障碍L1引导诱导开启无障碍服务，读取屏幕网银凭据与动态口令。

## 2. 端侧交互行为链（4 阶段）
1. 剥离高危静态权限以端到端加密安全工具名义上架官方应用商店 → 2. 启动后采用无障碍L1界面引导授予修改系统设置、上层绘制与无障碍服务权限 → 3. 将屏幕超时篡改为十分钟防止锁屏并监听全局活动窗口文本内容 → 4. 实时回传网银输入凭据、邮件正文及谷歌身份验证器双因素动态口令并远程点击转账

## 3. 权威披露原话与界面诱骗信号
> after installation it requires a single action from the victim – enable Android's Accessibility Service – to fully unleash the app's malicious functionality.

## 4. 3B Agent 端侧防御与检测要点
对零静态敏感权限却索取无障碍窗口文本读取与自动延长息屏时间的商店应用实施运行态行为审计。

## 5. 权威一手信源
- [Insidious Android malware gives up all malicious features but one to gain stealth - ESET Research](https://www.welivesecurity.com/2020/05/22/insidious-android-malware-gives-up-all-malicious-features-but-one-gain-stealth/)
