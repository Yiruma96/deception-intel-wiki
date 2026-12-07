---
title: "[事件] 澳大利亚ACSC（cyber.gov.au）2025年SIEM优先日志指南确立macOS Gatekeeper（syspolicy.exec）、Installer与MDM核心端侧审计子系统基线"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "澳大利亚与全球"
date: "2025-05"
hop: "Hop-135B"
ui_self_check: "澳大利亚网络安全中心（ACSC）官方实战指南明确了macOS端点对抗Gatekeeper绕过、假安装器与恶意MDM必须采集的五大核心统一日志子系统（com.apple.syspolicy.exec、com.apple.mac.install、SoftwareUpdate等）。"
---

# [事件] 澳大利亚ACSC（cyber.gov.au）2025年SIEM优先日志指南确立macOS Gatekeeper（syspolicy.exec）、Installer与MDM核心端侧审计子系统基线

## 0. §四.4 界面诱骗一句话自检
> 澳大利亚网络安全中心（ACSC）官方实战指南明确了macOS端点对抗Gatekeeper绕过、假安装器与恶意MDM必须采集的五大核心统一日志子系统（com.apple.syspolicy.exec、com.apple.mac.install、SoftwareUpdate等）。

## 1. 事件摘要与核心载体
澳大利亚网络安全中心（ACSC，cyber.gov.au）于2025年5月27日发布《Priority logs for SIEM ingestion: Practitioner guidance》，在第14章专门制定了Apple macOS端侧安全审计的权威日志基线：明确要求将Gatekeeper的Syspolicyd策略与com.apple.syspolicy.exec子系统、macOS Installer与软件更新的Softwareupdated策略及com.apple.mac.install / com.apple.SoftwareUpdate / com.apple.SoftwareUpdateMacController / com.apple.mobileassetd子系统、以及Mobile Device Management（MDM）端点事件列为最高优先级采集对象，为端侧HSDR检测DMG/PKG假安装器绕过Gatekeeper与违规MDM下发提供国家级标准遥测清单。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者在macOS终端尝试借假DMG/PKG安装器、终端去隔离或恶意MDM描述文件实施权限诱导与落地 → 2. 端侧统一日志系统在com.apple.syspolicy.exec（Gatekeeper）、com.apple.mac.install（安装器）与MDM子系统产生底层遥测记录 → 3. SIEM与端侧HSDR按ACSC优先级清单实时关联未公证执行、异常安装器调用与非受管MDM变更 → 4. 在木马完成持久化与凭据窃取前触发精准溯源与拦截

## 3. 权威披露核心信号与界面诱骗机制
> 澳大利亚ACSC 2025实践指南将com.apple.syspolicy.exec、com.apple.mac.install与MDM日志列为macOS端点必须优先接入SIEM的核心安全遥测。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应默认订阅并结构化解析com.apple.syspolicy.exec、com.apple.mac.install与MDM子系统事件，用于高置信度捕获Gatekeeper绕过与假安装器落地。

## 5. 权威一手信源
- [Priority logs for SIEM ingestion: Practitioner guidance (Apple macOS Endpoint Logs) - ACSC (cyber.gov.au)](https://www.cyber.gov.au/publication/priority-logs-for-siem-ingestion-practitioner-guidance)
