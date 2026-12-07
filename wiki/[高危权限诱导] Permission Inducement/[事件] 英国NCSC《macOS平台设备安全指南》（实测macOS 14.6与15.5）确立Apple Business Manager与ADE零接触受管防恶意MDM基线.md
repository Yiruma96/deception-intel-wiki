---
title: "[事件] 英国NCSC《macOS平台设备安全指南》（实测macOS 14.6与15.5）确立Apple Business Manager与ADE零接触受管防恶意MDM基线"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "英国与全球"
date: "2025-06"
hop: "Hop-136B"
ui_self_check: "英国国家网络安全中心（NCSC）针对macOS 14.6与15.5实测发布的国家级安全基线，明确通过Apple授权渠道采购、绑定Apple Business Manager（ABM）与自动设备注册（ADE）锁死合法MDM，防范外部恶意MDM与非受管配置植入。"
---

# [事件] 英国NCSC《macOS平台设备安全指南》（实测macOS 14.6与15.5）确立Apple Business Manager与ADE零接触受管防恶意MDM基线

## 0. §四.4 界面诱骗一句话自检
> 英国国家网络安全中心（NCSC）针对macOS 14.6与15.5实测发布的国家级安全基线，明确通过Apple授权渠道采购、绑定Apple Business Manager（ABM）与自动设备注册（ADE）锁死合法MDM，防范外部恶意MDM与非受管配置植入。

## 1. 事件摘要与核心载体
英国国家网络安全中心（NCSC）发布《Device security guidance | Platform Guides | macOS》（于2025年6月在macOS 14.6与15.5完成最新实测并开源推荐配置文件）：指南围绕企业与政务Mac部署，明确要求采用Apple Silicon（或配T2安全芯片机型）保障硬件级Secure Boot与全盘加密，并强制通过Apple授权渠道将设备序列号绑定至Apple Business Manager（ABM）以启用自动化设备注册（ADE），确保终端在首次开机接触业务资源前即锁定组织唯一合法MDM并应用安全策略，从供应链与注册源头封堵外部恶意MDM描述文件诱导接管。

## 2. 端侧交互行为链（4 阶段）
1. 面向未绑定企业ABM/ADE零接触托管的散装或个人Mac，攻击者通过社工网页诱导手动安装第三方恶意MDM描述文件 → 2. 若企业遵循英国NCSC macOS基线通过ABM与ADE在开箱阶段即自动锁定组织唯一受信任MDM并下发限制策略 → 3. 终端阻止用户自行安装未受管第三方.mobileconfig或绕过Gatekeeper限制 → 4. 显著压缩恶意描述文件与假安装器在组织Mac机群中的落地成功率

## 3. 权威披露核心信号与界面诱骗机制
> 英国NCSC 2025年6月实测macOS指南确立ABM与ADE零接触注册绑定合法MDM作为防御非受管配置与权限失控的首要硬件/托管基线。

## 4. 3B Agent 端侧防御与检测要点
企业端侧HSDR与资产基线审计应对照英国NCSC macOS推荐配置，核查设备是否已绑定合法ABM/ADE组织MDM并禁止非授权本地描述文件手动安装。

## 5. 权威一手信源
- [Device security guidance | Platform Guides | macOS - UK NCSC](https://www.ncsc.gov.uk/collection/device-security-guidance/platform-guides/macos)
