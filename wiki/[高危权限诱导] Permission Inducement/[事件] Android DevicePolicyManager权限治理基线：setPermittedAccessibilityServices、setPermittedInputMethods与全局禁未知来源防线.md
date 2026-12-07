# [事件] Android DevicePolicyManager权限治理基线：setPermittedAccessibilityServices、setPermittedInputMethods与全局禁未知来源防线

- **追踪批次**：`Hop-154A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：Android官方DevicePolicyManager API规范赋予受管设备白名单锁死允许启用的无障碍服务（setPermittedAccessibilityServices）、输入法（setPermittedInputMethods）与全局禁止未知来源安装（DISALLOW_INSTALL_UNKNOWN_SOURCES_GLOBALLY），构成企业级根治A1/A2/A5诱骗的终极系统策略。

## 1. 机制与诱骗面综述

Android Developers官方《DevicePolicyManager API Reference》集中定义了Android平台最高级别的安全策略控制接口：通过setPermittedAccessibilityServices()可将全机可启用的无障碍服务严格锁定于系统预置白名单（彻底免疫一切L0–L4侧载无障碍木马诱导），通过setPermittedInputMethods()封禁非信任第三方键盘（根除IME击键窃密），配合DISALLOW_INSTALL_UNKNOWN_SOURCES_GLOBALLY在全设备所有资料中统一阻断未知来源APK安装（注：官方文档提示ADB仍不受该单条限制，须叠加DISALLOW_DEBUGGING_FEATURES封死）。

## 2. 端侧四阶段交互链

1. 消费端用户面对层出不穷的无障碍、第三方键盘与未知来源APK诱导防不胜防 → 2. 在受管终端上，调用DevicePolicyManager.setPermittedAccessibilityServices()、setPermittedInputMethods()与DISALLOW_INSTALL_UNKNOWN_SOURCES_GLOBALLY叠加DISALLOW_DEBUGGING_FEATURES，可从系统层一举封死四条最主要诱骗链 → 3. 攻击者在白名单锁死的设备上即便话术再逼真，系统设置中恶意无障碍与键盘开关亦处于彻底不可勾选态 → 4. 消费端反诱骗智能体可据此构建“高敏金融保护模式”白名单对照策略，实时拦截任何非白名单无障碍/IME激活企图

## 3. 核心要点提炼

> DevicePolicyManager以无障碍白名单、输入法白名单与全局禁未知来源+禁调试四联策略，构成从OS层根治Android高危权限诱骗的终极基线。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

企业Android终端应强制部署无障碍与IME白名单及全局禁侧载+禁ADB策略；消费端HSDR可对非白名单无障碍与键盘激活实施等效高危阻断。

## 5. 一手验证来源

- [DevicePolicyManager | API reference - Android Developers](https://developer.android.com/reference/android/app/admin/DevicePolicyManager)
