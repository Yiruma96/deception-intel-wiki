# [事件] Android Enterprise官方Dedicated Devices静默装包指南（PackageInstaller.Session）：全托管设备无交互静默安装与系统通知留痕边界

- **追踪批次**：`Hop-158A`
- **涉及地区**：全球
- **披露/更新时间**：2026-10
- **§0 准入自检**：Android Enterprise官方文档Dedicated devices cookbook（2026-10-23更新）明确全托管设备（Android 6.0+）及关联工作资料（Android 9.0+）的管理员可通过PackageInstaller.Session无用户交互静默安装或卸载APK，并由系统强制发出管理员装包通知，揭示恶意DPC入网后静默投递二次窃密木马的A2+A3组合风险。

## 1. 机制与诱骗面综述

依据Android Enterprise官方《Dedicated devices cookbook》规范（2026-10-23更新）：在普通消费设备上应用调用`PackageInstaller.Session`安装APK必须经过用户手动确认，但在全托管设备（Android 6.0+）及关联次级用户/工作资料（Android 9.0+）下，拥有管理员身份的DPC可在完全无需用户交互的情况下静默安装、更新或卸载任意APK，系统仅在安装完成后向设备用户展示一条“应用已由您的管理员安装/更新”的系统通知。一旦受害者被诱骗接入恶意DPC，攻击者即可彻底绕过常规A2侧载限制、未知来源开关与受限设置拦截，直接静默批量植入无障碍木马、监听工具与假金融App，同时通过话术安抚受害者忽略“管理员已安装应用”的系统通知。

## 2. 端侧四阶段交互链

1. 受害者在被诱导完成恶意DPC企业托管入网后，设备落入攻击者全托管控制范围 → 2. 恶意DPC在后台拉取无障碍远控与银行木马APK，直接调用`PackageInstaller.Session`执行零交互静默安装，绕过所有未知来源与安装确认弹窗 → 3. 系统顶部弹出“您的管理员已安装/更新应用”透明提示通知，骗子在语音或聊天中轻描淡写称“那是系统自动同步的合规安全组件，不用管” → 4. 静默植入的恶意应用随之在后台静默获得预授权限或展开新一轮金融窃密

## 3. 核心要点提炼

> 全托管DPC的`PackageInstaller.Session`零交互静默装包能力可完全架空消费端A2安装防线，个人设备一旦出现“管理员已安装应用”通知即为已遭恶意托管接管的铁证。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR应将非正规企业设备上的DPC静默装包事件列为最高危告警，即时校验所装APK的签名信誉与敏感权限清单；page-tagger与3B Agent需向用户明确解读“由管理员安装”通知的真实含义，识破骗子“自动同步安全组件”的掩盖话术并引导脱离恶意托管。

## 5. 一手验证来源

- [Dedicated devices cookbook | Android Enterprise](https://developer.android.com/work/dpc/dedicated-devices/cookbook)
