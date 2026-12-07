---
title: "[事件] Android 9企业安全特性与临时用户隔离：DISALLOW_SYSTEM_ERROR_DIALOGS压制崩溃提示与多用户会话数据清零机制"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-08"
hop: "Hop-150A"
ui_self_check: "Android 9企业特性文档涵盖LOCK_TASK_FEATURE细粒度锁控、DISALLOW_SYSTEM_ERROR_DIALOGS压制系统崩溃/ANR弹窗及MAKE_USER_EPHEMERAL临时会话用户自动清零，勾勒公用共享终端防凭据残留与防流氓DPC静默掩盖异常的攻防双面。"
---

# [事件] Android 9企业安全特性与临时用户隔离：DISALLOW_SYSTEM_ERROR_DIALOGS压制崩溃提示与多用户会话数据清零机制

## 0. §四.4 界面诱骗一句话自检
> Android 9企业特性文档涵盖LOCK_TASK_FEATURE细粒度锁控、DISALLOW_SYSTEM_ERROR_DIALOGS压制系统崩溃/ANR弹窗及MAKE_USER_EPHEMERAL临时会话用户自动清零，勾勒公用共享终端防凭据残留与防流氓DPC静默掩盖异常的攻防双面。

## 1. 事件摘要与核心载体
Android Enterprise官方《Android 9 为企业应用提供的功能》系统定义了共享专用终端（COSU）的会话隔离与界面静默策略：设备所有者可通过MAKE_USER_EPHEMERAL创建在退出后自动销毁应用与数据的临时用户，防止公共自助/轮班设备上残留前一用户的金融与办公登录态；同时支持通过DISALLOW_SYSTEM_ERROR_DIALOGS压制应用崩溃或无响应（ANR）系统错误对话框，以及细粒度组合LOCK_TASK_FEATURE_HOME/NOTIFICATIONS/KEYGUARD/GLOBAL_ACTIONS。在安全审计视角下，非合规DPC滥用DISALLOW_SYSTEM_ERROR_DIALOGS亦可掩盖后台恶意组件异常崩溃痕迹。

## 2. 端侧交互行为链（4 阶段）
1. 公共共享终端或企业轮班设备若未启用MAKE_USER_EPHEMERAL临时会话隔离，前序用户的敏感登录态与剪贴板凭据极易被后续人员或驻留软件窃取 → 2. 启用临时用户与细粒度LOCK_TASK_FEATURE后，会话结束即刻清零应用数据并阻断越权跳转 → 3. 反面若个人设备遭流氓DPC接管，攻击者可叠加DISALLOW_SYSTEM_ERROR_DIALOGS压制恶意插件崩溃提示与异常告警窗 → 4. 端侧防线需审计异常DPC策略组合，严禁个人设备被施加隐藏错误框与锁定电源菜单的专用机限制

## 3. 权威披露核心信号与界面诱骗机制
> Android 9企业特性以MAKE_USER_EPHEMERAL防共享终端凭据残留，同时其DISALLOW_SYSTEM_ERROR_DIALOGS在遭流氓DPC滥用时可掩盖恶意进程异常。

## 4. 3B Agent 端侧防御与检测要点
共享终端应强制启用MAKE_USER_EPHEMERAL临时会话；端侧合规检查应对个人设备存在DISALLOW_SYSTEM_ERROR_DIALOGS或LOCK_TASK_FEATURE_NONE限制触发高危告警。

## 5. 权威一手信源
- [Android 9 为企业应用提供的功能 | Android Enterprise](https://developer.android.com/work/versions/android-9.0?hl=zh-cn)
