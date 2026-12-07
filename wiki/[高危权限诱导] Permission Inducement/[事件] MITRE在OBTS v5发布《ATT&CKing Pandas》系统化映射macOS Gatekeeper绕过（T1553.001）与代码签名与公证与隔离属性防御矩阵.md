---
title: "[事件] MITRE在OBTS v5发布《ATT&CKing Pandas》系统化映射macOS Gatekeeper绕过（T1553.001）与代码签名与公证与隔离属性防御矩阵"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-10"
hop: "Hop-133B"
ui_self_check: "MITRE在Objective by the Sea v5系统拆解macOS防线规避技术矩阵，聚焦Gatekeeper绕过（ATT&CK T1553.001）、代码签名与公证（T1553.002）、File Quarantine扩展属性数据库位置及XProtect检测盲区。"
---

# [事件] MITRE在OBTS v5发布《ATT&CKing Pandas》系统化映射macOS Gatekeeper绕过（T1553.001）与代码签名与公证与隔离属性防御矩阵

## 0. §四.4 界面诱骗一句话自检
> MITRE在Objective by the Sea v5系统拆解macOS防线规避技术矩阵，聚焦Gatekeeper绕过（ATT&CK T1553.001）、代码签名与公证（T1553.002）、File Quarantine扩展属性数据库位置及XProtect检测盲区。

## 1. 事件摘要与核心载体
MITRE Corporation安全研究员在Objective by the Sea v5发表演讲《ATT&CKing Pandas》，面向macOS端侧防御体系构建了与MITRE ATT&CK精确对齐的防御规避知识图谱：重点拆解从Gatekeeper、Apple Notarization公证、Code Signing（T1553.002）、File Quarantine文件隔离数据库与扩展属性（com.apple.quarantine）到XProtect的完整执行前审查链，并系统归类在野攻击者绕过Gatekeeper（T1553.001）的典型战术——包括剥离隔离扩展属性、利用未打隔离标的下载/解压通道以及借助脚本解释器规避二进制公证核验，为macOS端侧遥测与规则编排提供标准化MITRE框架参考。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者将未公证或滥用签名证书的macOS载荷投递至终端并触发File Quarantine隔离标记 → 2. 围绕ATT&CK T1553.001（Gatekeeper Bypass）与T1553.002（Code Signing）实施扩展属性剥离、脚本直跑或非隔离通道投递 → 3. 绕过Gatekeeper、Notarization与XProtect静态拦截链无弹窗启动运行 → 4. 进入后续TCC授权诱导、假密码框窃密与持久化阶段

## 3. 权威披露核心信号与界面诱骗机制
> MITRE OBTS v5系统映射macOS File Quarantine数据库、扩展属性、Notarization、Gatekeeper（T1553.001）与Code Signing（T1553.002）的完整对抗与检测矩阵。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应按照MITRE T1553.001/T1553.002映射全面监控Quarantine数据库变更、xattr隔离标记剥离及未公证二进制跳过syspolicyd校验直接执行的异常遥测。

## 5. 权威一手信源
- [ATT&CKing Pandas (MITRE ATT&CK macOS Gatekeeper & Quarantine Matrix) - OBTS v5](https://objectivebythesea.org/v5/talks/OBTS_v5_cSelf.pdf)
