---
title: "[事件] Apple官方CertificateListCommand指令规范：AllowInspection枚举证书与DDM声明式证书盲区（须联查StatusSecurityCertificateList）"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-152B"
ui_self_check: "Apple开发者官方文档CertificateListCommand明确查询已装证书需AllowInspection权限且用户注册仅返回MDM推送证书，并特别披露该传统指令“不返回声明式设备管理（DDM）安装的证书”（须改用StatusSecurityCertificateList监控），补齐端侧排查伪造根证书的关键盲区。"
---

# [事件] Apple官方CertificateListCommand指令规范：AllowInspection枚举证书与DDM声明式证书盲区（须联查StatusSecurityCertificateList）

## 0. §四.4 界面诱骗一句话自检
> Apple开发者官方文档CertificateListCommand明确查询已装证书需AllowInspection权限且用户注册仅返回MDM推送证书，并特别披露该传统指令“不返回声明式设备管理（DDM）安装的证书”（须改用StatusSecurityCertificateList监控），补齐端侧排查伪造根证书的关键盲区。

## 1. 事件摘要与核心载体
综合Apple Developer官方《CertificateListCommand》与《Certificate List》端点规范：该指令允许持有Inspect Profile Manifest（AllowInspection）权限的MDM服务端枚举macOS与iOS上已安装的根证书与身份证书（ManagedOnly=false可查全量证书）。文档同时揭示了一处极易导致安全审计漏报的架构盲区：传统CertificateListCommand不会返回经由Declarative Device Management（DDM）安装的证书，必须同步监控DDM状态项StatusSecurityCertificateList，否则攻击者或异常声明式配置植入的信任证书将逃脱传统MDM证书盘点。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过描述文件或异常声明式配置向目标Mac植入伪造CA根证书以支撑HTTPS中间人流量劫持 → 2. 若企业安全巡检仅依赖传统CertificateListCommand而未接入DDM的StatusSecurityCertificateList状态上报，经声明式通道落地的证书将形成检测盲区 → 3. 反面在流氓MDM场景下，攻击者亦可借CertificateListCommand（ManagedOnly=false）摸底受害者本机已装企业内网CA与客户端身份证书清单 → 4. 端侧防线需同时覆盖传统钥匙串信任列表与DDM声明式证书状态，确保无盲区拦截任何未授权根证书

## 3. 权威披露核心信号与界面诱骗机制
> Apple CertificateListCommand不返回声明式设备管理（DDM）安装的证书，安全巡检须同步关联StatusSecurityCertificateList以防伪造根证书漏报。

## 4. 3B Agent 端侧防御与检测要点
企业与端侧证书信任审计应同时比对本机System Keychain、CertificateListCommand与DDM StatusSecurityCertificateList三源数据，彻底封堵伪造根证书盲区。

## 5. 权威一手信源
- [CertificateListCommand | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/certificatelistcommand)
- [Certificate List | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/certificate-list-command)
