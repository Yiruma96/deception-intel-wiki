# [事件] Android Enterprise官方Dedicated Devices专用设备与扫码部署规范：恢复出厂QR码入网诱导与Kiosk锁定滥用面

- **追踪批次**：`Hop-158A`
- **涉及地区**：全球
- **披露/更新时间**：2026-03
- **§0 准入自检**：Android Enterprise官方文档Dedicated devices overview（2026-03-05更新）详述了专用设备通过恢复出厂设置+扫描部署QR码/NFC贴近进入Device Policy Controller（DPC）全托管与Lock Task Mode（Kiosk锁定）的流程，直接映射黑产以“兼职测试/租机激活”诱导受害者刷机扫码交出全机控制权的A3高危社工链路。

## 1. 机制与诱骗面综述

依据Android Enterprise官方《Dedicated devices overview》规范（2026-03-05更新）：Android专用设备（Dedicated Devices，常用于物流手持终端、酒店自助机与数字标牌）允许企业通过“恢复出厂设置 → 在开机向导扫描包含DPC配置的QR码（或NFC碰一碰/输入标识符）”将整台设备移交自定义DPC与`Lock Task Mode`（单应用Kiosk锁定）全面接管。在野“手机分期监管锁”“高薪兼职测机”“二手低价机诈骗”等黑产场景中，攻击者滥用该企业部署入口：诱导受害者在开机初始化页面连续点击屏幕6次唤出QR码扫描器，扫描骗子发来的恶意DPC入网二维码，从而赋予攻击者远高于普通Device Admin的Device Owner最高权限，可随时远程锁屏勒索、禁用设置页并强制锁定在指定讨债/诈骗界面。

## 2. 端侧四阶段交互链

1. 骗子以“零首付租机分期审核”“高薪App内测专用环境配置”为诱饵，通过聊天软件向受害者发送一张声称是“官方认证配置码”的QR二维码 → 2. 骗子远程视频指导受害者将手机恢复出厂设置（或使用新购机），在欢迎界面连续轻触6次触发Android Enterprise QR扫码入网向导 → 3. 面对系统弹出的“此设备归您的组织所有/IT管理员可监控和远程擦除设备”强警告页，骗子谎称“这是正常分期/测试授权提示，点接受下一步即可” → 4. 扫码配置完成后，恶意DPC立刻获得Device Owner权限并可随时激活Lock Task Mode锁死整机实施敲诈勒索

## 3. 核心要点提炼

> 开机向导连点6次扫QR码入网会直接交出Android最高级别Device Owner权限，任何非雇主IT资产却引导个人消费者扫码配置企业托管的行为均属极高危A3社工接管。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧3B Agent与反诈知识库应对聊天/通话中同时出现“恢复出厂设置”“开机界面连点六次”“扫描企业配置二维码”等组合话术触发红色防骗预警；系统端在QR入网确认页应强化非企业个人风险提示，HSDR需对非合规EMM签名DPC触发Lock Task Mode锁屏勒索行为留存取证与申诉解锁通道。

## 5. 一手验证来源

- [Dedicated devices overview | Android Enterprise](https://developer.android.com/work/dpc/dedicated-devices)
