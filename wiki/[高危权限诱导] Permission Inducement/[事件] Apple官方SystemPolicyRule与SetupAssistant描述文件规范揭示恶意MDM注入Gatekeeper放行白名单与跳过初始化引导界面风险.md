---
title: "[事件] Apple官方SystemPolicyRule与SetupAssistant描述文件规范揭示恶意MDM注入Gatekeeper放行白名单与跳过初始化引导界面风险"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-140B"
ui_self_check: "Apple官方SystemPolicyRule（macOS 10.8+）允许通过描述文件配置自定义Gatekeeper系统策略规则，配合SetupAssistant描述文件跳过新机安全初始化界面，在恶意MDM场景下可直接为未公证恶意载荷铺设免检放行通道。"
---

# [事件] Apple官方SystemPolicyRule与SetupAssistant描述文件规范揭示恶意MDM注入Gatekeeper放行白名单与跳过初始化引导界面风险

## 0. §四.4 界面诱骗一句话自检
> Apple官方SystemPolicyRule（macOS 10.8+）允许通过描述文件配置自定义Gatekeeper系统策略规则，配合SetupAssistant描述文件跳过新机安全初始化界面，在恶意MDM场景下可直接为未公证恶意载荷铺设免检放行通道。

## 1. 事件摘要与核心载体
综合Apple Developer官方设备管理规范《SystemPolicyRule》与《SetupAssistant》：前者（macOS 10.8+）支持在设备通道下发多组自定义Gatekeeper系统策略规则（Allow multiple payloads: macOS），若被恶意MDM滥用即可针对特定恶意二进制或路径预设策略放行规则，规避常规Gatekeeper拦截；后者则允许MDM定制并跳过macOS新机初始化（Setup Assistant）中的条款、隐私说明与安全配置页面，使遭供应链篡改或恶意MDM纳管的终端在用户未察觉安全基线缺失的状态下直接进入桌面。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过社工诱导注册恶意MDM或攻陷企业MDM获得macOS策略下发权限 → 2. 下发SystemPolicyRule配置描述文件，为后续投递的恶意二进制或特定签名添加Gatekeeper放行策略 → 3. 在设备初始化或重装场景叠加SetupAssistant描述文件跳过关键隐私与安全提示向导 → 4. 恶意载荷在终端零Gatekeeper阻断下静默落地并长期驻留

## 3. 权威披露核心信号与界面诱骗机制
> Apple官方SystemPolicyRule与SetupAssistant规范分别支持配置Gatekeeper自定义策略规则与跳过初始化向导，构成恶意MDM削弱启动审查的关键组合。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应审计全机生效的SystemPolicyRule列表（spctl --list），一旦发现非企业白名单签发的自定义Gatekeeper放行规则立即触发高危告警。

## 5. 权威一手信源
- [SystemPolicyRule | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/systempolicyrule)
- [SetupAssistant | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/setupassistant)
