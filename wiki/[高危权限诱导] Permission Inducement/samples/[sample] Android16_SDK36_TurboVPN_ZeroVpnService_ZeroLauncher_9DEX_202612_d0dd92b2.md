---
title: "Android 16（SDK 36）2026-12 伪装 TurboVPN（零 VpnService 却申请 36 权限无障碍+录屏 + 零图标实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "Android"
family: "FakeVPN-Android16-SpyRAT"
sha256: "d0dd92b217a827c00935475de878c38419f0e90fee51da336d5ad7ee5a5a4811"
first_seen: "2026-12-06"
source_pool: "live_malwarebazaar"
parent_event: "[事件] 911 S5僵尸网络伪装MaskVPN与DewVPN免费加速器诱导批准VpnService沦为犯罪代理案.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d0dd92b217a827c0\d0dd92b217a827c00935475de878c38419f0e90fee51da336d5ad7ee5a5a4811.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d0dd92b217a827c00935475de878c38419f0e90fee51da336d5ad7ee5a5a4811.zip"
attack_surface: ["Android-Accessibility-Abuse", "Android-MediaProjection-ScreenSpy", "Android-FakeVPN-Masquerade"]
coercion_mechanisms: ["fake-free-turbovpn-lure", "hidden-zero-launcher-persistence"]
evasion_techniques: ["android16-sdk36-targeting", "zero-vpnservice-in-vpn-app", "zero-launcher-activity-hiding", "randomized-hex-self-signed-cert"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# Android 16（SDK 36）2026-12 伪装 TurboVPN（零 VpnService 却申请 36 权限无障碍+录屏 + 零图标实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `d0dd92b217a827c00935475de878c38419f0e90fee51da336d5ad7ee5a5a4811` |
| **原始交付文件名 / 归档** | `turbovpn_stage2_vanta_core_d0dd92b217a8.apk` |
| **归属家族 / 赛道** | `FakeVPN-Android16-SpyRAT` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2026-12-06`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `627,818` 字节 |
| **本地落盘路径（永久留存）** | [d0dd92b217a827c00935475de878c38419f0e90fee51da336d5ad7ee5a5a4811.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d0dd92b217a827c0/d0dd92b217a827c00935475de878c38419f0e90fee51da336d5ad7ee5a5a4811.apk) |
| **本地归档路径** | [d0dd92b217a827c00935475de878c38419f0e90fee51da336d5ad7ee5a5a4811.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d0dd92b217a827c00935475de878c38419f0e90fee51da336d5ad7ee5a5a4811.zip) |
| **父级事件档案** | [[[事件] 911 S5僵尸网络伪装MaskVPN与DewVPN免费加速器诱导批准VpnService沦为犯罪代理案]] |

## 2. 核心发现摘要

2026-12-06 实时捕获的前沿 **Android 16（`targetSdk=36`）** 假 VPN 高危远控实样 `TurboVPN`（`pkg=com.lnyxhmys.mrndmdj`，36 项权限，`launchers=0`）。样本呈现极强的结构性伪造矛盾：**应用名冒充知名 VPN 工具 `TurboVPN`，Manifest 中竟连 `VpnService` 都没有声明（`vpn=0`）**，却注册了 `AccessibilityService` + `NotificationListenerService`，并在 DEX 内集齐 **9 项顶级监控与操控原语**（5 项无障碍自动手势/内容读取 + `mediaprojection_capture` 录屏 + `keyguard_pin_check` + `package_installer_session` + `webview_js_interface`），证书为自动化生成的十六进制随机串 `CN=c0dd5194c279, O=4b4f38d081`。

## 3. 逆向与静态结构实证

- 名 VPN 实零 VPN 的极端场景矛盾：`app_name = TurboVPN`，`vpn=0`、`a11y=1`、`notif=1`、`launchers=0`，且直接面向 Android 16（`SDK 36`）编译。
- 9 项全栈控制原语：DEX 命中 `a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`mediaprojection_capture`、`keyguard_pin_check`、`package_installer_session` 与 `webview_js_interface`。
- 自动化十六进制一包一签：`CN=c0dd5194c279, OU=Mobile, O=4b4f38d081` 明显非正版 TurboVPN 商业发行证书。

## 4. 完整诱导与攻击链还原

借免费加速器/翻墙软件诱骗侧载 `TurboVPN` -> 由前置投放器安装后无桌面图标隐身 -> 诱导开启无障碍、通知监听与录屏 -> 后台实施手势代点、锁屏 PIN 窃取、网银 WebView 覆盖与实时录屏。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Accessibility-Abuse`, `Android-MediaProjection-ScreenSpy`, `Android-FakeVPN-Masquerade`
- **诱导心理机制**：`fake-free-turbovpn-lure`, `hidden-zero-launcher-persistence`
- **对抗逃逸特征**：`android16-sdk36-targeting`, `zero-vpnservice-in-vpn-app`, `zero-launcher-activity-hiding`, `randomized-hex-self-signed-cert`
- **分层落地判定**：`SG` 针对声称 VPN 工具（`TurboVPN`）却 `vpn=0` 且 `a11y=1 + notif=1 + launchers=0 + mediaprojection` 的绝对矛盾实现 100% 静态判黑；`HSDR` 与 `page-tagger` 拦截无障碍代点与录屏请求。
