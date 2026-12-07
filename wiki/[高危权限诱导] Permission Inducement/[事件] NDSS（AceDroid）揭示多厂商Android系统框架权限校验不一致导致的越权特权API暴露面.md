---
title: "[事件] NDSS（AceDroid）揭示多厂商Android系统框架权限校验不一致导致的越权特权API暴露面"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-02"
hop: "Hop-129A"
ui_self_check: "由于不同Android OEM厂商在定制系统框架时权限访问控制检查实现不统一，恶意应用无需申请高危权限即可利用定制ROM中漏检或弱校验的系统服务接口越权执行敏感动作。"
---

# [事件] NDSS（AceDroid）揭示多厂商Android系统框架权限校验不一致导致的越权特权API暴露面

## 0. §四.4 界面诱骗一句话自检
> 由于不同Android OEM厂商在定制系统框架时权限访问控制检查实现不统一，恶意应用无需申请高危权限即可利用定制ROM中漏检或弱校验的系统服务接口越权执行敏感动作。

## 1. 事件摘要与核心载体
NDSS论文《AceDroid: Normalizing Diverse Android Access Control Checks for Inconsistency Detection》系统分析原生AOSP与多家OEM深度定制Android框架之间的权限校验规范差异：通过将分散于系统服务中的异构访问控制逻辑归一化建模，研究揭示大量因厂商二次开发引入的权限校验缺失或强弱不一致缺陷，使未获相应危险权限的普通应用在特定定制机型上仍可直接调用特权系统服务接口，绕过面向用户的标准运行时权限询问与告知流程。

## 2. 端侧交互行为链（4 阶段）
1. 恶意应用伪装常规工具落地目标Android定制机型，规避在Manifest中直接声明敏感危险权限 → 2. 探测当前OEM系统服务中存在访问控制校验不一致或漏检的特权接口 → 3. 绕过标准运行时权限弹窗直接向目标系统服务发起IPC调用 → 4. 静默获取原本须经用户明确授权方可访问的系统能力或隐私数据

## 3. 权威披露核心信号与界面诱骗机制
> NDSS AceDroid实证OEM定制Android框架中的访问控制校验不一致会直接形成无弹窗特权API暴露面，绕过标准用户权限边界。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应建立跨OEM系统服务权限基线清单，HSDR对非系统签名应用直接调用定制厂商私有Binder敏感接口的行为实施强制权限核验与阻断。

## 5. 权威一手信源
- [AceDroid: Normalizing Diverse Android Access Control Checks for Inconsistency Detection - NDSS](https://www.ndss-symposium.org/wp-content/uploads/2018/02/ndss2018_08-1_Aafer_paper.pdf)
