---
title: "[事件] Android 13企业安全变更（2026-10更新）：Wi-Fi与蓝牙安全日志标准化与废弃配网自定义徽标（PROVISIONING_LOGO_URI）防假企业配网仿冒"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-150A"
ui_self_check: "2026年10月2日更新的Android 13企业安全变更文档明确默认强制联网配网、将Wi-Fi/蓝牙事件纳入PP_MDF标准SecurityLog，并彻底废弃PROVISIONING_LOGO_URI禁止自定义配网徽标，直接堵死流氓DPC仿冒知名企业Logo诱导扫码配网的视觉伪装。"
---

# [事件] Android 13企业安全变更（2026-10更新）：Wi-Fi与蓝牙安全日志标准化与废弃配网自定义徽标（PROVISIONING_LOGO_URI）防假企业配网仿冒

## 0. §四.4 界面诱骗一句话自检
> 2026年10月2日更新的Android 13企业安全变更文档明确默认强制联网配网、将Wi-Fi/蓝牙事件纳入PP_MDF标准SecurityLog，并彻底废弃PROVISIONING_LOGO_URI禁止自定义配网徽标，直接堵死流氓DPC仿冒知名企业Logo诱导扫码配网的视觉伪装。

## 1. 事件摘要与核心载体
Android Enterprise官方《Android 13 中的企业功能新变化》（2026年10月2日更新）落地了三项面向企业配网与审计的加固：将此前仅存logcat的Wi-Fi与蓝牙连接事件标准化迁入SecurityLog以满足Common Criteria（PP_MDF）合规要求；默认要求公司自有设备配置过程必须联网校验（离线须显式声明EXTRA_PROVISIONING_ALLOW_OFFLINE）；尤为关键的是，Android 13起彻底废弃android.app.extra.PROVISIONING_LOGO_URI，不再允许配置流程加载任意外部企业Logo，从而有效遏制黑产在假入职/假租机扫码配网中加载伪造银行或大厂徽标以博取受害者信任。

## 2. 端侧交互行为链（4 阶段）
1. 黑灰产在“套路贷租机”或假企业入职扫码配网骗局中，曾借PROVISIONING_LOGO_URI在系统设备所有者配网屏渲染高仿知名企业或运营商徽标 → 2. Android 13起彻底废弃配网自定义徽标并强制默认联网校验，削弱流氓DPC在系统配网界面的品牌仿冒能力 → 3. 攻击者转而在扫码前的外部聊天/网页话术中加强品牌伪造，诱导受害者忽略系统原生文字警告盲目点选下一步 → 4. 端侧防线需在扫码配网前夕拦截非官方企业来源的配网二维码，并对Wi-Fi/蓝牙异常配对关联SecurityLog审计

## 3. 权威披露核心信号与界面诱骗机制
> Android 13彻底废弃配网自定义徽标（PROVISIONING_LOGO_URI）并强制默认联网配网，直接削弱流氓设备所有者扫码配网的品牌视觉仿冒能力。

## 4. 3B Agent 端侧防御与检测要点
端侧3B Agent与相机扫码防线应对扫描含PROVISIONING_DEVICE_ADMIN_COMPONENT_NAME的陌生二维码触发最高危防流氓控机警告。

## 5. 权威一手信源
- [Android 13 中的企业功能新变化 | Android Enterprise](https://developer.android.com/work/versions/android-13?hl=zh-cn)
