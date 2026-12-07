---
title: "[事件] Apple Platform Security《AirDrop security》与《Sending passwords》：近场P2P投毒诱导与凭据仅限联系人边界"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-12"
hop: "Hop-145B"
ui_self_check: "Apple官方AirDrop安全与密码发送文档阐明AirDrop经BLE与点对点Wi-Fi TLS直连传文件且发送密码强制锁定Contacts Only模式，但近场社工仍可诱导用户切换“所有人”接收恶意DMG/.mobileconfig或伪装联系人套取密码共享。"
---

# [事件] Apple Platform Security《AirDrop security》与《Sending passwords》：近场P2P投毒诱导与凭据仅限联系人边界

## 0. §四.4 界面诱骗一句话自检
> Apple官方AirDrop安全与密码发送文档阐明AirDrop经BLE与点对点Wi-Fi TLS直连传文件且发送密码强制锁定Contacts Only模式，但近场社工仍可诱导用户切换“所有人”接收恶意DMG/.mobileconfig或伪装联系人套取密码共享。

## 1. 事件摘要与核心载体
综合Apple官方《AirDrop security》与《Sending passwords to other users or Apple devices》：AirDrop通过低功耗蓝牙（BLE）发现与Apple点对点Wi-Fi TLS加密直连在近场设备间离线传输文件，无需经过互联网或无线路由器审计；针对凭据分享，系统强制将AirDrop发送密码锁定在“仅限联系人（Contacts Only）”模式且需接收方显式同意后方可写入Password AutoFill钥匙串。在会议、咖啡馆、机场等线下近场场景中，攻击者可利用“文件传不过去请把AirDrop临时调成所有人（10分钟）”的话术绕过企业邮件/网络边界，直接向目标Mac投递恶意DMG安装器或.mobileconfig描述文件。

## 2. 端侧交互行为链（4 阶段）
1. 在会议室、展会或公共办公区，攻击者以“快速传一份演讲PPT/会议Wi-Fi配置”为由，诱导目标Mac用户将AirDrop接收权限临时切换为“所有人” → 2. 攻击者经离线点对点Wi-Fi通道直接向受害Mac投送伪装为文档的恶意DMG、脚本压缩包或.mobileconfig描述文件，完全绕过企业邮件网关与Web代理审查 → 3. 受害者基于面对面社交信任点击“接受”并直接打开，触发假安装器或恶意配置安装 → 4. 端侧防线需对经AirDrop落地的可执行文件、DMG、脚本与描述文件执行与互联网下载同等严格的Gatekeeper/quarantine与载荷审计

## 3. 权威披露核心信号与界面诱骗机制
> AirDrop经点对点Wi-Fi离线直传文件可绕过网络网关审查，线下近场社工诱导临时开启“所有人”接收恶意DMG或描述文件构成隐蔽投毒面。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应对AirDrop下载目录落地的.dmg、.pkg、.command、.mobileconfig文件强制执行与浏览器下载同级的风险审计与二次确认拦截。

## 5. 权威一手信源
- [AirDrop security - Apple Support](https://support.apple.com/guide/security/airdrop-security-sec2261183f4/web)
- [Sending passwords to other users or Apple devices - Apple Support](https://support.apple.com/guide/security-pdf/sending-passwords-sec8839a8de2/web)
