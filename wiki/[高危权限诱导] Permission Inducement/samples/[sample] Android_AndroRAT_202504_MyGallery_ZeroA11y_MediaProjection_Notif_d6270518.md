---
title: "Android 2025-04 AndroRAT 仿相册应用 My Gallery（25 权限零无障碍 + 通知监听 + 录屏/虚拟显示实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "Android"
family: "AndroRAT"
sha256: "d62705186c488bb26fccdb1404931223a887004fd6704ac1483e599a15e92792"
first_seen: "2025-04-20"
source_pool: "live_malwarebazaar"
parent_event: "[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d62705186c488bb2\d62705186c488bb26fccdb1404931223a887004fd6704ac1483e599a15e92792.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d62705186c488bb26fccdb1404931223a887004fd6704ac1483e599a15e92792.zip"
attack_surface: ["Android-Notification-Listener", "Android-MediaProjection-ScreenSpy", "Android-VirtualDisplay-Abuse"]
coercion_mechanisms: ["fake-private-gallery-app-lure"]
evasion_techniques: ["zero-manifest-a11y-declaration", "legacy-targetsdk-21-permission-bypass", "android-debug-key-signing"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Android 2025-04 AndroRAT 仿相册应用 My Gallery（25 权限零无障碍 + 通知监听 + 录屏/虚拟显示实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `d62705186c488bb26fccdb1404931223a887004fd6704ac1483e599a15e92792` |
| **原始交付文件名 / 归档** | `9452673652cee123f62a87f12e2894df.apk` |
| **归属家族 / 赛道** | `AndroRAT` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2025-04-20`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,474,976` 字节 |
| **本地落盘路径（永久留存）** | [d62705186c488bb26fccdb1404931223a887004fd6704ac1483e599a15e92792.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d62705186c488bb2/d62705186c488bb26fccdb1404931223a887004fd6704ac1483e599a15e92792.apk) |
| **本地归档路径** | [d62705186c488bb26fccdb1404931223a887004fd6704ac1483e599a15e92792.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d62705186c488bb26fccdb1404931223a887004fd6704ac1483e599a15e92792.zip) |
| **父级事件档案** | [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |

## 2. 核心发现摘要

2025-04-20 捕获的 `AndroRAT` 相册伪装远控 `My Gallery`（`pkg=com.newapps.gallery.galleryapp`，25 权限，`targetSdk=21`，`Android Debug` 签名）。同样放弃 Manifest 无障碍声明（`a11y=0`），改以 `NotificationListenerService` + **`notif_listener_jump`**（主动拉起系统通知访问设置页）叠加 **`mediaprojection_capture` + `virtual_display`** 实施通知 OTP 窃取与屏幕实时偷窥。

## 3. 逆向与静态结构实证

- 相册外衣与录屏/通知监听极端越界：普通图库应用却申报 25 项权限并集成 `NotificationListenerService`、`notif_listener_jump`、`mediaprojection_capture`、`virtual_display`。
- 降级 `targetSdk=21` 与 `Android Debug` 调试证书进一步坐实其恶意自编译性质。

## 4. 完整诱导与攻击链还原

以私密相册应用诱骗侧载 -> 启动后主动调用 `notif_listener_jump` 引导开启通知读取权限并诱授录屏 -> 后台截获全部聊天/银行验证码通知并回传屏幕画面。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Android-Notification-Listener`, `Android-MediaProjection-ScreenSpy`, `Android-VirtualDisplay-Abuse`
- **诱导心理机制**：`fake-private-gallery-app-lure`
- **对抗逃逸特征**：`zero-manifest-a11y-declaration`, `legacy-targetsdk-21-permission-bypass`, `android-debug-key-signing`
- **分层落地判定**：`SG` 针对图库类应用申报 `NotificationListenerService` + `MediaProjection` + `Android Debug` 证书直接判黑；`HSDR` 拦截侧载相册应用拉起系统通知监听与屏幕捕获；`3B-Agent` 结合场景-权限严重错位阻断。
