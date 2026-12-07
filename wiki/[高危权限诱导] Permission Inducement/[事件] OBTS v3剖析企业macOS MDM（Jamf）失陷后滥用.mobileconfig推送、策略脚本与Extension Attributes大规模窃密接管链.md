---
title: "[事件] OBTS v3剖析企业macOS MDM（Jamf）失陷后滥用.mobileconfig推送、策略脚本与Extension Attributes大规模窃密接管链"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2019-08"
hop: "Hop-134B"
ui_self_check: "OBTS v3系统演示攻击者针对macOS企业MDM（Jamf）注册门户与API实施口令喷洒与接管后，借MDM静默推送恶意.mobileconfig配置描述文件、下发定向策略脚本及监听Extension Attributes批量窃取凭据。"
---

# [事件] OBTS v3剖析企业macOS MDM（Jamf）失陷后滥用.mobileconfig推送、策略脚本与Extension Attributes大规模窃密接管链

## 0. §四.4 界面诱骗一句话自检
> OBTS v3系统演示攻击者针对macOS企业MDM（Jamf）注册门户与API实施口令喷洒与接管后，借MDM静默推送恶意.mobileconfig配置描述文件、下发定向策略脚本及监听Extension Attributes批量窃取凭据。

## 1. 事件摘要与核心载体
Objective by the Sea v3演讲（Calum Hall & Luke Roberts）深入剖析企业级macOS设备管理体系（以Jamf Pro/JSS为代表）的攻防杀伤链：报告指出MDM平台天然具备向全网Mac无感推送.mobileconfig配置描述文件、执行高权限定向策略与脚本（Policies & Scripts）以及借Extension Attributes无差别采集终端数据的“超级特权”；攻击者一旦通过JamfSniper口令喷洒注册门户/API、或经JamfExplorer/JamfDumper窃取执行策略与API凭据，即可零弹窗向目标Mac批量静默推送恶意根证书、代理配置与持久化载荷，构成比单机社工诱导安装描述文件更具规模化杀伤力的MDM供应链接管面。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者对企业macOS MDM注册门户与管理API实施口令喷洒或凭据窃取（如JamfSniper/JamfExplorer模式） → 2. 获取MDM控制台权限后批量导出既有策略、脚本与扩展属性中的硬编码凭据 → 3. 利用MDM合法信任通道向全网受管Mac静默下发恶意.mobileconfig配置描述文件（含根证书/代理/TCC白名单）与Root级执行脚本 → 4. 在终端用户零弹窗感知下完成企业级macOS集群接管

## 3. 权威披露核心信号与界面诱骗机制
> OBTS v3实证失陷的macOS MDM平台可直接推送恶意.mobileconfig与Root级策略脚本，并借Extension Attributes实现无差别凭据与数据采集。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR与企业SOC需对MDM下发的新增根证书、非预期TCC隐私白名单及非常规时段批量执行的MDM策略脚本建立双人审批与异常行为告警。

## 5. 权威一手信源
- [Attacking Jamf & Enterprise macOS MDM (.mobileconfig & Policies) - OBTS v3](https://objectivebythesea.org/v3/talks/OBTS_v3_cHall_lRoberts.pdf)
