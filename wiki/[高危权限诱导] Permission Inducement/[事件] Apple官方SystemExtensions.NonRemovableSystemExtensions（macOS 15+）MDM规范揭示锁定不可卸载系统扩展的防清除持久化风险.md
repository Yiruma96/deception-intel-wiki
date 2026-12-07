---
title: "[事件] Apple官方SystemExtensions.NonRemovableSystemExtensions（macOS 15+）MDM规范揭示锁定不可卸载系统扩展的防清除持久化风险"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-137B"
ui_self_check: "macOS 15.0+新增SystemExtensions.NonRemovableSystemExtensions MDM字典，可按Team ID与Bundle ID将指定系统扩展锁定为不可移除状态，若遭恶意MDM滥用将令窃密或流量劫持扩展极难被终端用户手动清除。"
---

# [事件] Apple官方SystemExtensions.NonRemovableSystemExtensions（macOS 15+）MDM规范揭示锁定不可卸载系统扩展的防清除持久化风险

## 0. §四.4 界面诱骗一句话自检
> macOS 15.0+新增SystemExtensions.NonRemovableSystemExtensions MDM字典，可按Team ID与Bundle ID将指定系统扩展锁定为不可移除状态，若遭恶意MDM滥用将令窃密或流量劫持扩展极难被终端用户手动清除。

## 1. 事件摘要与核心载体
Apple Developer官方设备管理规范《SystemExtensions.NonRemovableSystemExtensions》（macOS 15.0+）披露了Sequoia及后续版本引入的系统扩展防卸载机制：MDM可通过映射Team Identifier与System Extension Bundle Identifier字典，将指定网络扩展（Network Extension / 内容过滤 / 透明代理）或端点扩展强制锁定为“不可移除（non-removable）”。在企业安全中该特性用于防止员工私自卸载EDR，但在恶意MDM诱导或企业MDM失陷场景下，攻击者可反向利用该键值将恶意透明代理或监控系统扩展锁死在macOS 15+终端上，大幅抬高受害者与应急人员的清除成本。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者借社工诱导或攻陷企业MDM获取对macOS 15+终端的设备管理控制权 → 2. 部署伪装网络加速或安全过滤的恶意macOS系统扩展（System Extension） → 3. 下发SystemExtensions.NonRemovableSystemExtensions策略字典，按Team ID与Bundle ID将该恶意扩展锁定为不可移除 → 4. 受害者常规卸载与禁用操作均被系统拒绝，恶意扩展长期稳固接管终端网络或监控面

## 3. 权威披露核心信号与界面诱骗机制
> Apple官方规范揭示macOS 15+ MDM可通过NonRemovableSystemExtensions将指定系统扩展锁定为不可移除，在恶意MDM场景下形成极高防卸载持久化风险。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应将个人/非白名单企业Mac出现NonRemovableSystemExtensions配置列为最高级别异常持久化告警，并核验被锁定扩展的Team ID合法性。

## 5. 权威一手信源
- [SystemExtensions.NonRemovableSystemExtensions | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/systemextensions/nonremovablesystemextensions-data.dictionary)
