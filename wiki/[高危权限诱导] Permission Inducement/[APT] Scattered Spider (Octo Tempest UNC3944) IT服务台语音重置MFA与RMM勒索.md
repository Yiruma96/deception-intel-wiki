---
title: "[APT] Scattered Spider (Octo Tempest / UNC3944) IT服务台语音重置MFA与RMM勒索"
category: "高危权限诱导"
hop: "Hop 22A"
active_period: "2023–2025"
region: "欧美及全球多行业企业"
target_os: "Windows / VMware ESXi / Cloud Identity"
schema_version: v2.1
actor_type: "APT"
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 22A"
---

# [APT] Scattered Spider (Octo Tempest / UNC3944) IT服务台语音重置MFA与RMM勒索

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2023–2025 ｜ **主要波及地区**：欧美及全球多行业企业 ｜ **目标端侧**：Windows / VMware ESXi / Cloud Identity ｜ **关联组织/家族**：Scattered Spider / Octo Tempest / UNC3944

## 一、事件核心摘要

以英语母语社工为核心的威胁集群，冒充员工致电企业 IT Helpdesk 绕过身份核验重置密码与 MFA，继而部署合法远程监控管理工具（RMM）横向渗透并向 ESXi 虚拟化层投放 DragonForce 等勒索软件。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 信息侦察与社工准备：收集企业员工公开资料与 IT Helpdesk 流程，挑选高权限或运维目标。
- 2. 语音冒充重置 MFA：直接致电 IT 服务台冒充员工申请重置域密码与多因素认证设备。
- 3. 合法 RMM 持久化：登录企业 SSO 与 VPN 后快速部署 AnyDesk/ScreenConnect 等商业 RMM 工具实现隐蔽驻留。
- 4. 虚拟化层勒索变现：横向接管云租户与 VMware ESXi 宿主机，窃取敏感数据并投放 DragonForce 等勒索载荷。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 典型手法：Helpdesk Vishing + MFA Reset + 商业 RMM 工具滥用 + ESXi 勒索（DragonForce）。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG: 监控异常 RMM 安装包下载与非工作时段 Helpdesk 链接；HSDR: 识别新设备绑定 MFA 后立即出现异地/商用 RMM 进程；3B Agent: 结合语音重置与高危远程协助话术触发强拦截。

## 五、一手权威信源

- [Protecting customers from Octo Tempest attacks across multiple industries - Microsoft](https://www.microsoft.com/en-us/security/blog/2025/07/16/protecting-customers-from-octo-tempest-attacks-across-multiple-industries/)
- [CISA Advisory AA23-320A: Scattered Spider](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-320a)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202511_AnyDesk_ExemsiUnregisteredWrapper_ZeroUAC_MSI_c111b711|Windows 2025-11 AnyDesk 商业 RMM 无 UAC 二次封装 MSI 2.msi（exemsi.com 未注册打包器 + BZ.ELEVATE_EXECUTABLE=never 实样）]]（`c111b711e6e5` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202508_ConnectWise_FrenchAdobeFlashPDF_ScreenConnectMSI_9ab20ec2|Windows 2025-08 ConnectWise 航旅主题法语假 Adobe Flash PDF（Accelya NDC SPRK 诱下 ScreenConnect 持久控制 MSI 实样）]]（`9ab20ec2ce6e` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_ConnectWise_ScreenConnect_ValidDigiCertG4_MSI_ec51b84f|Windows 2026-12 ConnectWise ScreenConnect 合法 DigiCert G4 签名商业 RMM 武器化 MSI（硬编码攻击者中继实样）]]（`ec51b84f7c42` · `Windows` · 本地实样已落盘）
