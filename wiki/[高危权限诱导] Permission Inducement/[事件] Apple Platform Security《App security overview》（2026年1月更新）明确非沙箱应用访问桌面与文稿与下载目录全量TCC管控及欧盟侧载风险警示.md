---
title: "[事件] Apple Platform Security《App security overview》（2026年1月更新）明确非沙箱应用访问桌面与文稿与下载目录全量TCC管控及欧盟侧载风险警示"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球与欧盟"
date: "2026-01"
hop: "Hop-142B"
ui_self_check: "Apple于2026年1月更新应用安全总览，强调macOS对Desktop、Documents、Downloads等关键目录的文件访问保护同时覆盖沙箱与非沙箱应用，并同步警示欧盟第三方分发/侧载生态下更高的恶意软件与欺诈暴露面。"
---

# [事件] Apple Platform Security《App security overview》（2026年1月更新）明确非沙箱应用访问桌面与文稿与下载目录全量TCC管控及欧盟侧载风险警示

## 0. §四.4 界面诱骗一句话自检
> Apple于2026年1月更新应用安全总览，强调macOS对Desktop、Documents、Downloads等关键目录的文件访问保护同时覆盖沙箱与非沙箱应用，并同步警示欧盟第三方分发/侧载生态下更高的恶意软件与欺诈暴露面。

## 1. 事件摘要与核心载体
Apple官方《Apple Platform Security — App security overview》（2026年1月28日最新更新）全面总结了Apple跨平台原生端侧防御能力对照表（App Notarization、Kext Exclude List、MAC、Mandatory Code Signing、SIP、Gatekeeper、Application Firewall、eficheck、Packet Filter pf与File Quarantine）：重点重申在macOS上，无论应用本身是否启用App Sandbox，凡试图访问Desktop、Documents、Downloads等关键用户隐私区域均受系统文件访问控制（TCC）强约束；同时官方明确指出即便采取了额外保障措施，欧盟替代分发与侧载场景下用户仍面临显著更高的恶意软件、金融欺诈与社工骗局风险。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者在macOS互联网分发渠道或欧盟替代分发渠道投放非沙箱窃密应用 → 2. 应用落地后试图直接遍历Desktop、Documents与Downloads目录窃取敏感文档与钱包备份时，仍会触发macOS TCC文件访问弹窗阻断 → 3. 攻击者遂叠加“需要访问下载/桌面目录以完成修复或导入”话术诱骗用户点击允许，或转向利用无TCC保护目录/宿主进程继承绕过 → 4. 端侧3B Agent需在非沙箱新安装应用首次请求Desktop/Documents/Downloads访问权时给出意图一致性核验

## 3. 权威披露核心信号与界面诱骗机制
> Apple 2026年1月应用安全总览重申macOS关键隐私目录（Desktop/Documents/Downloads）对沙箱与非沙箱应用均实施强访问控制，并警示侧载渠道更高的欺诈风险。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应将刚落地且未进App Store的非沙箱应用连续请求Desktop、Documents与Downloads目录TCC授权列为典型信息窃取器（InfoStealer）前置特征。

## 5. 权威一手信源
- [App security overview - Apple Platform Security](https://support.apple.com/guide/security/app-security-overview-sec35dd877d0/web)
