---
title: "[事件] OBTS v7深入剖析macOS XPC全局服务客户端校验缺失提权面与Endpoint Security对bootstrap_look_up的审计盲区"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-10"
hop: "Hop-124B"
ui_self_check: "由于macOS默认XPC全局服务对所有本地进程可达，一旦第三方特权助手未严格组合校验证书链、Team ID、Hardened Runtime与Audit Token，低权限恶意软件即可免弹窗滥用XPC提权至Root，且bootstrap_look_up可绕过Sonoma+常规XPC连接事件审计。"
---

# [事件] OBTS v7深入剖析macOS XPC全局服务客户端校验缺失提权面与Endpoint Security对bootstrap_look_up的审计盲区

## 0. §四.4 界面诱骗一句话自检
> 由于macOS默认XPC全局服务对所有本地进程可达，一旦第三方特权助手未严格组合校验证书链、Team ID、Hardened Runtime与Audit Token，低权限恶意软件即可免弹窗滥用XPC提权至Root，且bootstrap_look_up可绕过Sonoma+常规XPC连接事件审计。

## 1. 事件摘要与核心载体
Objective by the Sea v7演讲《Mac, Where's My Bootstrap?》（Csaba Fitzl & B. Dalton）系统拆解macOS XPC进程间通信的本地提权与数据窃取攻击面：由于全局XPC服务默认对全机所有进程开放连接，开发者若遗漏苹果/开发者证书链校验、Bundle ID/Team ID限定、Hardened Runtime与Library Validation检查或未使用Audit Token（以防PID复用竞争），极易被低权限恶意软件利用实现零弹窗本地提权（LPE）与敏感数据窃取（如Microsoft AutoUpdate CVE-2020-0984与Twitch 0day）；研究同时指出macOS Sonoma起虽新增Endpoint Security XPC连接事件，但调用bootstrap_look_up(...)并不会触发常规XPC连接ES事件，形成端侧检测盲区。

## 2. 端侧交互行为链（4 阶段）
1. 低权限恶意载荷落地macOS终端后枚举本地launchd托管的第三方高权限XPC全局服务 → 2. 探测目标XPC服务是否缺失Team ID、Hardened Runtime或Audit Token严格客户端校验 → 3. 绕过常规用户密码弹窗直接向弱校验特权XPC服务发起非法请求（并可借bootstrap_look_up规避常规XPC ES连接事件） → 4. 借特权助手上下文实现本地Root提权或免TCC弹窗窃取敏感数据

## 3. 权威披露核心信号与界面诱骗机制
> OBTS v7揭示弱校验XPC服务是macOS零弹窗本地提权与越权窃密高发面，且bootstrap_look_up不会触发常规Endpoint Security XPC连接事件，需结合双端代码签名审计补齐盲区。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需审计非苹果特权XPC服务的双端代码签名（Team ID/Hardened Runtime/Audit Token）合法性，并对未知进程异常连接第三方特权更新助手XPC实施拦截。

## 5. 权威一手信源
- [Mac, Where's My Bootstrap? - OBTS v7](https://objectivebythesea.org/v7/talks/OBTS_v7_fCsaba_bDalton.pdf)
