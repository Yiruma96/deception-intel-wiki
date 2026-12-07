# [事件] Android Enterprise官方Always-on VPN与防卸载策略（DISALLOW_CONFIG_VPN与setUninstallBlocked）：企业常驻隧道无弹窗机制与恶意DPC锁机对照

- **追踪批次**：`Hop-158A`
- **涉及地区**：全球
- **披露/更新时间**：2026-10
- **§0 准入自检**：Android Enterprise官方文档Networking and telephony（2026-10-23更新）揭示企业托管设备可免弹窗强制启用Always-on VPN，并叠加DISALLOW_CONFIG_VPN、DISALLOW_DEBUGGING_FEATURES与DevicePolicyManager.setUninstallBlocked彻底封锁用户关闭或卸载，构成识别恶意MDM/DPC入网诱导后锁死网络与防卸载链（A3+A8）的关键依据。

## 1. 机制与诱骗面综述

依据Android Enterprise官方《Networking and telephony》规范（2026-10-23更新）：在企业托管设备（Company-owned device）上，设备策略控制器（DPC）可为实现`VpnService`的应用配置Always-on VPN，使系统在应用更新、Wi-Fi/蜂窝切换及设备重启后自动无感重连，且无需向用户弹出VPN同意对话框；同时管理员可叠加`DISALLOW_CONFIG_VPN`禁止用户修改VPN设置、`DISALLOW_DEBUGGING_FEATURES`禁止通过`adb`绕过，并调用`DevicePolicyManager.setUninstallBlocked`彻底锁定应用不可卸载。这一高权限组合在灰黑产“贷款租机锁机”“假兼职企业入网”“远程监管木马”中被广泛滥用——攻击者先以“办理低息分期/入职测试需扫码加入企业安全管理”诱导受害者激活恶意DPC，一旦接管即静默部署Always-on VPN接管全机流量并封死卸载与调试退路。

## 2. 端侧四阶段交互链

1. 骗子以“分期购机激活”“高薪远程测试入职”或“安全账户托管”为由，诱导受害者安装恶意DPC或扫码进入企业托管配置 → 2. 恶意DPC获取高危设备管理权限后，无需再次弹窗即静默绑定Always-on VPN，强制全机流量经由攻击者中继节点 → 3. 恶意策略同步下发`DISALLOW_CONFIG_VPN`与`setUninstallBlocked`，导致受害者在系统设置中发现VPN开关置灰且恶意App无法卸载 → 4. 攻击者借此长期垄断受害者网络入口并实施勒索解锁或金融流量劫持

## 3. 核心要点提炼

> Always-on VPN免弹窗自启叠加`DISALLOW_CONFIG_VPN`与`setUninstallBlocked`可将A3设备管理与A8本地VPN熔合为“不可关闭、不可卸载”的终极持久控制链。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG与3B Agent应在任何个人消费设备触发企业DPC托管/工作资料配置界面时发出最高级别风险拦截，明确提示“允许后对方可免弹窗锁定VPN与禁止卸载”；HSDR需对非已知合规EMM厂商签名的DPC下发`DISALLOW_CONFIG_VPN`与`setUninstallBlocked`组合策略触发强告警与应急恢复引导。

## 5. 一手验证来源

- [Networking and telephony | Android Enterprise](https://developer.android.com/work/dpc/network-telephony)
