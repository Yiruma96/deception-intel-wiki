---
title: "[事件] IEEE TDSC 2025（RansomSentry）基于2,376例Android勒索样本建模悬浮窗锁屏、设备管理器重置PIN与威胁话术检测"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-04"
hop: "Hop-129A"
ui_self_check: "实证2,376例Android勒索软件样本，归类不可逃逸全屏SYSTEM_ALERT_WINDOW悬浮窗锁屏、借设备管理器调用DevicePolicyManager.resetPassword()篡改锁屏PIN及前台勒索威胁话术三大核心特征。"
---

# [事件] IEEE TDSC 2025（RansomSentry）基于2,376例Android勒索样本建模悬浮窗锁屏、设备管理器重置PIN与威胁话术检测

## 0. §四.4 界面诱骗一句话自检
> 实证2,376例Android勒索软件样本，归类不可逃逸全屏SYSTEM_ALERT_WINDOW悬浮窗锁屏、借设备管理器调用DevicePolicyManager.resetPassword()篡改锁屏PIN及前台勒索威胁话术三大核心特征。

## 1. 事件摘要与核心载体
IEEE Transactions on Dependable and Secure Computing（IEEE TDSC 2025）发表《RansomSentry: Runtime Detection of Android Ransomware With Compiler-Based Instrumentation》，收集并实证2,376例近期Android勒索软件样本，系统刻画三大端侧权限诱导与锁屏阻断模式：模式A为诱获SYSTEM_ALERT_WINDOW权限后调用WindowManager.addView()强加不可逃逸的全屏悬浮窗锁死屏幕；模式B为诱导授予设备管理器（Device Admin）权限后调用DevicePolicyManager.resetPassword()篡改设备解锁PIN；模式C为通过Activity劫持阻断正常交互并在前台以文字或图片展示清晰可读的恐吓勒索话术；研究提出在安装编译阶段插桩敏感API并结合前台勒索文本识别实现运行期精准拦截。

## 2. 端侧交互行为链（4 阶段）
1. 勒索软件伪装热门工具或色情/游戏应用诱导用户安装，并分步骗取SYSTEM_ALERT_WINDOW悬浮窗或设备管理器（BIND_DEVICE_ADMIN）权限 → 2. 调用WindowManager.addView()弹出不可关闭的全屏置顶窗口，或借DevicePolicyManager.resetPassword()强行重置用户解锁PIN → 3. 持续劫持前台Activity阻断返回与卸载操作 → 4. 在锁屏界面以文字或图片展示恐吓与赎金勒索话术逼迫受害者付费解锁

## 3. 权威披露核心信号与界面诱骗机制
> IEEE TDSC 2025基于2,376例样本明确不可逃逸全屏悬浮窗、DevicePolicyManager.resetPassword()篡改PIN与前台威胁话术构成Android锁屏勒索核心行为指纹。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR与page-tagger应联合监控WindowManager.addView()全屏无关闭按钮窗口、DevicePolicyManager.resetPassword()调用与前台勒索/恐吓文本语义，一旦共现立即终止并回滚PIN。

## 5. 权威一手信源
- [RansomSentry: Runtime Detection of Android Ransomware With Compiler-Based Instrumentation - IEEE TDSC 2025](https://www.computer.org/csdl/journal/tq/2025/04/10840300/23wB7kmBStG)
