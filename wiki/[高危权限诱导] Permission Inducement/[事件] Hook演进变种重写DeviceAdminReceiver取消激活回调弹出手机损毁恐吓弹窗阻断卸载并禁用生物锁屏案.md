---
title: "[事件] Hook演进变种重写DeviceAdminReceiver取消激活回调弹出手机损毁恐吓弹窗阻断卸载并禁用生物锁屏案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球金融用户"
date: "2023-09"
hop: "Hop-101A"
ui_self_check: "受害者察觉手机异常进入系统设置尝试取消恶意应用的设备管理员权限准备卸载时，系统立刻弹出写有“Your mobile is die”的死亡恐吓警告框，且指纹解锁被禁用、每次输错或输对锁屏密码均被木马实时监听。"
---

# [事件] Hook演进变种重写DeviceAdminReceiver取消激活回调弹出手机损毁恐吓弹窗阻断卸载并禁用生物锁屏案

## 0. §四.4 界面诱骗一句话自检
> 受害者察觉手机异常进入系统设置尝试取消恶意应用的设备管理员权限准备卸载时，系统立刻弹出写有“Your mobile is die”的死亡恐吓警告框，且指纹解锁被禁用、每次输错或输对锁屏密码均被木马实时监听。

## 1. 事件摘要与核心载体
NCC Group安全研究团队对比逆向ERMAC与Hook两代Android银行木马代码演进时披露其针对`DeviceAdminReceiver`的系统级社工反制与锁屏窃密机制：木马在利用无障碍服务或社工引导获取`BIND_DEVICE_ADMIN`设备管理员特权后，不仅声明禁用锁屏生物识别特性（如关闭指纹传感器迫使机主改用纯数字/图案密码）并借助`USES_POLICY_WATCH_LOGIN`实时挂钩`onPasswordFailed`与`onPasswordSucceeded`监控解锁尝试，更专门重写了`onDisableRequested()`系统回调——每当受害者前往设置试图撤销设备管理员授权时，即刻利用系统原生警告对话框弹出“Your mobile is die”等设备变砖损毁恐吓文案劝退用户放弃卸载。

## 2. 端侧交互行为链（4 阶段）
1. 木马借更新伪装与无障碍联动激活`DeviceAdminReceiver`设备管理员组件获取`DevicePolicyManager`特权 → 2. 调用策略接口禁用系统Keyguard指纹识别等生物特征解锁，逼迫受害者在解锁界面手动输入明文PIN或密码 → 3. 借助`USES_POLICY_WATCH_LOGIN`监听锁屏密码输入成功与失败回调配合覆盖层窃取解锁凭据 → 4. 重写`onDisableRequested()`回调，在用户进入系统设置尝试取消激活管理员时弹出“Your mobile is die”恐吓警告阻挠卸载

## 3. 权威披露原话与界面诱骗信号
> NCC Group技术逆向报告指出，新版Hook木马全面扩展了DeviceAdminReceiver子类，不仅利用策略禁用锁屏指纹识别并监控登录密码输入，还在用户尝试关闭设备管理员时触发onDisableRequested弹出“Your mobile is die”恐吓提示。

## 4. 3B Agent 端侧防御与检测要点
在SG静态图谱层将非MDM企业管理类APK同时声明`USES_POLICY_DISABLE_KEYGUARD_FEATURES`、`USES_POLICY_WATCH_LOGIN`及重写`onDisableRequested`返回恐吓性自然语言字符串列为高置信度银行木马指纹。

## 5. 权威一手信源
- [From ERMAC to Hook: Investigating DeviceAdminReceiver Abuse and Keyguard Disabling in Android Malware - NCC Group](https://www.nccgroup.com/research/from-ermac-to-hook-investigating-the-technical-differences-between-two-android-malware-variants/)
