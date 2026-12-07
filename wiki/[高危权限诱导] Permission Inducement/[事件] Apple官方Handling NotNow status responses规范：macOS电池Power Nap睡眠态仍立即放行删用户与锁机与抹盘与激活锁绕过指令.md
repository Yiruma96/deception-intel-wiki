---
title: "[事件] Apple官方Handling NotNow status responses规范：macOS电池Power Nap睡眠态仍立即放行删用户与锁机与抹盘与激活锁绕过指令"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-150B"
ui_self_check: "Apple开发者官方文档《Handling NotNow status responses》披露macOS在电池供电Power Nap睡眠态虽拒绝常规指令，但明确豁免并立即执行DeleteUserCommand、DeviceLockCommand、EraseDeviceCommand与ActivationLockBypassCodeCommand，揭示夜间合盖锁机/抹盘勒索窗口。"
---

# [事件] Apple官方Handling NotNow status responses规范：macOS电池Power Nap睡眠态仍立即放行删用户与锁机与抹盘与激活锁绕过指令

## 0. §四.4 界面诱骗一句话自检
> Apple开发者官方文档《Handling NotNow status responses》披露macOS在电池供电Power Nap睡眠态虽拒绝常规指令，但明确豁免并立即执行DeleteUserCommand、DeviceLockCommand、EraseDeviceCommand与ActivationLockBypassCodeCommand，揭示夜间合盖锁机/抹盘勒索窗口。

## 1. 事件摘要与核心载体
Apple Developer官方《Handling NotNow status responses》披露了macOS MDM指令调度的一个极高安全含金量细节：当Mac处于电池供电的Power Nap睡眠态时，设备会对常规管理指令回复NotNow暂缓执行，但系统明确对九类高危指令给予立即执行豁免——包括DeleteUserCommand（删除本地用户）、DeviceLockCommand（远程锁机）、EraseDeviceCommand（远程抹盘）、RestartDeviceCommand、ShutDownDeviceCommand、UserListCommand、ActivationLockBypassCodeCommand与UnlockUserAccountCommand。这意味着一旦Mac白天被诱骗注册了流氓MDM，攻击者即便在受害者夜间合盖休眠期间依然能秒级完成拉取激活锁绕过码、删用户、锁机或抹盘。

## 2. 端侧交互行为链（4 阶段）
1. 受害者白天在不知情下安装了伪装为办公工具或加速器的流氓MDM描述文件，夜间将MacBook合盖待机 → 2. 攻击者趁受害者离线休息时段，向处于Power Nap状态的Mac推送ActivationLockBypassCodeCommand、DeviceLockCommand或EraseDeviceCommand → 3. 依据macOS NotNow豁免清单，系统不等待唤醒即刻执行上述高危指令，受害者次日开盖即面对锁死或已清空的电脑 → 4. 端侧防线必须在描述文件安装前夕即阻断流氓MDM入网，而非寄望于设备休眠或离线延迟处置

## 3. 权威披露核心信号与界面诱骗机制
> macOS在电池Power Nap休眠态仍对DeleteUser、DeviceLock、EraseDevice与ActivationLockBypassCode等九类高危MDM指令立即放行，使流氓MDM可实现夜间静默锁机抹盘。

## 4. 3B Agent 端侧防御与检测要点
端侧安全策略应在检测到个人Mac异常新增未知MDM配置时立即触发在线断网隔离与一键引导移除，防止夜间Power Nap窗口遭远端锁机抹盘。

## 5. 权威一手信源
- [Handling NotNow status responses | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/handling-notnow-status-responses)
