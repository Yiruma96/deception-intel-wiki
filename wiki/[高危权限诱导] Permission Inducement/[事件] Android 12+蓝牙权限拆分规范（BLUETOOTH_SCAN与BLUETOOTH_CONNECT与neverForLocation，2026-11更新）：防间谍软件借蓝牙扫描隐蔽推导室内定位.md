---
title: "[事件] Android 12+蓝牙权限拆分规范（BLUETOOTH_SCAN与BLUETOOTH_CONNECT与neverForLocation，2026-11更新）：防间谍软件借蓝牙扫描隐蔽推导室内定位"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-11"
hop: "Hop-152A"
ui_self_check: "Android官方蓝牙权限指南与2026年11月跨平台BLE参考明确Android 12+将蓝牙权限细分为BLUETOOTH_SCAN与BLUETOOTH_CONNECT并要求非定位场景声明neverForLocation，揭示灰黑产刻意省略neverForLocation借周边BLE信标隐蔽追踪用户轨迹的套路。"
---

# [事件] Android 12+蓝牙权限拆分规范（BLUETOOTH_SCAN与BLUETOOTH_CONNECT与neverForLocation，2026-11更新）：防间谍软件借蓝牙扫描隐蔽推导室内定位

## 0. §四.4 界面诱骗一句话自检
> Android官方蓝牙权限指南与2026年11月跨平台BLE参考明确Android 12+将蓝牙权限细分为BLUETOOTH_SCAN与BLUETOOTH_CONNECT并要求非定位场景声明neverForLocation，揭示灰黑产刻意省略neverForLocation借周边BLE信标隐蔽追踪用户轨迹的套路。

## 1. 事件摘要与核心载体
综合Android Developers官方《蓝牙权限》与《iOS to Android: Comprehensive Bluetooth LE》（2026年11月13日更新）：Android 12（API 31）起将旧版捆绑定位的蓝牙访问拆分为精细的BLUETOOTH_SCAN与BLUETOOTH_CONNECT运行时权限，并要求不依赖蓝牙推导物理位置的应用显式声明android:usesPermissionFlags="neverForLocation"（系统据此过滤可暴露位置的BLE信标）。在灰产追踪与间谍软件对抗中，恶意App常以“连接附近设备/优化音频”为由诱导用户授予附近设备（Nearby Devices）权限却刻意不声明neverForLocation，借周围Wi-Fi/BLE信标侧信道还原用户常驻场所与行动轨迹。

## 2. 端侧交互行为链（4 阶段）
1. 灰产工具或追踪软件若直接索要精准GPS定位（ACCESS_FINE_LOCATION）易引发用户高度警惕并遭拒绝 → 2. 攻击者转而以“发现附近智能设备/极速传输”话术诱导点击Android 12+的“附近设备”弹窗（BLUETOOTH_SCAN/CONNECT），同时在清单中刻意省略neverForLocation标志 → 3. 获权后恶意软件静默扫描周边BLE信标与固定蓝牙设备MAC/广播特征，结合云端信标库反推用户真实室内外位置 → 4. 端侧SG应审计非外设连接类应用申请BLUETOOTH_SCAN且未设neverForLocation标志的异常隐蔽定位意图

## 3. 权威披露核心信号与界面诱骗机制
> Android 12+以BLUETOOTH_SCAN叠加neverForLocation隔离蓝牙连接与位置推导，刻意省略neverForLocation成为追踪木马规避GPS弹窗的隐蔽定位手段。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应对非导航/非IoT类应用声明BLUETOOTH_SCAN却缺失neverForLocation标志触发隐蔽位置追踪告警。

## 5. 权威一手信源
- [蓝牙权限 | Connectivity - Android Developers](https://developer.android.com/develop/connectivity/bluetooth/bt-permissions?hl=zh-cn)
- [iOS to Android: Comprehensive Bluetooth LE - Android Developers](https://developer.android.com/agents/skills/migration/ios-to-android/references/bluetooth-ble)
