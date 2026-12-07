---
title: "[事件] 澳大利亚ACSC移动动态防御安全配置指南确立Android应用签名白名单（Signature Whitelist）自动清除非授权侧载基线"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "澳大利亚"
date: "2021-02"
hop: "Hop-137A"
ui_self_check: "澳大利亚网络安全中心（ACSC）官方移动防御配置指南明确以“Signature Whitelist（应用签名白名单）”替代传统黑名单，设备纳管时自动卸载全部非授权第三方应用，彻底消除侧载恶意APK生存空间。"
---

# [事件] 澳大利亚ACSC移动动态防御安全配置指南确立Android应用签名白名单（Signature Whitelist）自动清除非授权侧载基线

## 0. §四.4 界面诱骗一句话自检
> 澳大利亚网络安全中心（ACSC）官方移动防御配置指南明确以“Signature Whitelist（应用签名白名单）”替代传统黑名单，设备纳管时自动卸载全部非授权第三方应用，彻底消除侧载恶意APK生存空间。

## 1. 事件摘要与核心载体
澳大利亚网络安全中心（ACSC，cyber.gov.au）发布《Security configuration guide: Viasat Mobile Dynamic Defense》，在高安全等级移动终端配置实践中确立了默认拒绝式的“应用签名白名单（Signature Whitelist）”策略：区别于易被频繁换壳绕过的黑名单机制，ACSC建议同时启用Whitelist与Signature Whitelist并将默认允许清单置空（仅按明确业务场景逐一签发可信开发者签名），设备纳管后即自动卸载所有未授权第三方应用，从安装与运行根源彻底封堵互联网侧载与社工诱导安装木马。

## 2. 端侧交互行为链（4 阶段）
1. 传统黑名单查杀难以应对高频变种、换包名与多态加壳的侧载Android银行木马 → 2. 高敏行业或政务Android终端遵循ACSC指南启用默认置空的应用签名白名单（Signature Whitelist） → 3. 任何借SMS钓鱼或假客服诱导下载的非白名单签名APK均无法留存或自动遭清除 → 4. 从根源阻断后续无障碍、录屏与通知监听等高危权限诱导链

## 3. 权威披露核心信号与界面诱骗机制
> 澳大利亚ACSC移动安全配置指南明确推荐启用默认置空的Android应用签名白名单（Signature Whitelist），自动清除未授权第三方应用以根治侧载威胁。

## 4. 3B Agent 端侧防御与检测要点
高敏政企Android终端的端侧SG与管控策略宜采用签名白名单优先模式，对非白名单签名的侧载APK直接禁止安装与授予任何特殊系统权限。

## 5. 权威一手信源
- [Security configuration guide: Viasat Mobile Dynamic Defense - ACSC (cyber.gov.au)](https://www.cyber.gov.au/publication/security-configuration-guide-viasat-mobile-dynamic-defense)
