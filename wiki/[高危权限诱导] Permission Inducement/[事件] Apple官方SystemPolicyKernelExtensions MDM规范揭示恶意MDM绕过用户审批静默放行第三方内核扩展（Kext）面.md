---
title: "[事件] Apple官方SystemPolicyKernelExtensions MDM规范揭示恶意MDM绕过用户审批静默放行第三方内核扩展（Kext）面"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-141B"
ui_self_check: "Apple官方SystemPolicyKernelExtensions描述文件（macOS 10.13.2+）允许MDM预批准指定Team ID或Bundle ID的内核扩展加载，若遭恶意或失陷MDM滥用可绕过系统设置中的用户显式审批弹窗植入底层持久驱动。"
---

# [事件] Apple官方SystemPolicyKernelExtensions MDM规范揭示恶意MDM绕过用户审批静默放行第三方内核扩展（Kext）面

## 0. §四.4 界面诱骗一句话自检
> Apple官方SystemPolicyKernelExtensions描述文件（macOS 10.13.2+）允许MDM预批准指定Team ID或Bundle ID的内核扩展加载，若遭恶意或失陷MDM滥用可绕过系统设置中的用户显式审批弹窗植入底层持久驱动。

## 1. 事件摘要与核心载体
Apple Developer官方设备管理规范《SystemPolicyKernelExtensions》（macOS 10.13.2+）定义了集中管控macOS内核扩展（Kernel Extensions，Kext）审批策略的MDM Payload：正常情况下macOS加载第三方内核扩展必须在“隐私与安全性”中触发用户显式点击允许与重启确认，而通过该MDM载荷管理员可预先将特定开发者Team ID或Kext列入允许白名单，免去终端用户交互审批；一旦企业MDM失陷或存量Intel Mac被诱骗注册恶意MDM，攻击者即可借此绕过用户确认门槛部署高隐蔽内核级监控或流量拦截驱动。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过社工诱导注册恶意MDM或攻陷企业MDM获取存量macOS终端管理权 → 2. 下发SystemPolicyKernelExtensions描述文件，将恶意或易受攻击签名内核扩展的Team ID加入免审批白名单 → 3. 在终端免弹出常规隐私与安全性用户允许提示下加载目标内核扩展 → 4. 实现超越用户态EDR可见性的底层持久化与流量/键鼠窃密

## 3. 权威披露核心信号与界面诱骗机制
> Apple官方SystemPolicyKernelExtensions规范允许MDM预配置内核扩展放行策略，在恶意或失陷MDM场景下构成绕过用户审批加载底层驱动的高危面。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需审计全机KextPolicy与MDM下发的SystemPolicyKernelExtensions清单，对非官方白名单Team ID的内核扩展预批准策略触发最高级别阻断告警。

## 5. 权威一手信源
- [SystemPolicyKernelExtensions | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/systempolicykernelextensions)
