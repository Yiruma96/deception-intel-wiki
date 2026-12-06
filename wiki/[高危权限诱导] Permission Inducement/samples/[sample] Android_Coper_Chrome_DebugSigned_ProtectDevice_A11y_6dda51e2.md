---
title: "Android Coper 仿 Chrome（33 权限三高危组件 + Android Debug 签名 + 保护设备无障碍诱导实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "Android"
family: "Coper"
sha256: "6dda51e294cc343b50106676ad5708face3cfc7f16d99f69a34e4b3b85c632cc"
first_seen: "2023-08-18"
source_pool: "live_malwarebazaar"
parent_event: "[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6dda51e294cc343b\6dda51e294cc343b50106676ad5708face3cfc7f16d99f69a34e4b3b85c632cc.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6dda51e294cc343b50106676ad5708face3cfc7f16d99f69a34e4b3b85c632cc.zip"
attack_surface: ["Android-Accessibility-Abuse", "Android-DeviceAdmin-Persistence", "Android-Notification-Listener"]
coercion_mechanisms: ["fake-chrome-update-lure", "protect-your-device-a11y-persuasion"]
evasion_techniques: ["android-debug-key-signing", "encrypted-stub-dex", "single-char-and-random-arsc-keys"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# Android Coper 仿 Chrome（33 权限三高危组件 + Android Debug 签名 + 保护设备无障碍诱导实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `6dda51e294cc343b50106676ad5708face3cfc7f16d99f69a34e4b3b85c632cc` |
| **原始交付文件名 / 归档** | `update.apk` |
| **归属家族 / 赛道** | `Coper` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2023-08-18`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,538,627` 字节 |
| **本地落盘路径（永久留存）** | [6dda51e294cc343b50106676ad5708face3cfc7f16d99f69a34e4b3b85c632cc.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6dda51e294cc343b/6dda51e294cc343b50106676ad5708face3cfc7f16d99f69a34e4b3b85c632cc.apk) |
| **本地归档路径** | [6dda51e294cc343b50106676ad5708face3cfc7f16d99f69a34e4b3b85c632cc.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6dda51e294cc343b50106676ad5708face3cfc7f16d99f69a34e4b3b85c632cc.zip) |
| **父级事件档案** | [[[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码]] |

## 2. 核心发现摘要

与 `Octo` `45dbfe5c` 高度同源的 **`Coper`** 仿 `Chrome` 实样（`pkg=com.fullnamef`，33 权限，`a11y=1 + admin=1 + notif=1`）。ARSC 同样以单字符键 `a -> Chrome` 配随机键 `hpdaKyBMLAZ -> Enable this service to protect your d...`，实证 `Coper` 与 `Octo` 长期共享同一套混淆打包模板与无障碍安全保护诱导话术，签发证书为默认 `CN=Android Debug` 调试钥。

## 3. 逆向与静态结构实证

- 跨家族同源模板铁证：对比 `Octo`（`45dbfe5c`）与 `Coper`（`6dda51e2`），两者均采用 `key='a'` 存应用名 + 11–14 位随机字母键存 `Enable this service to protect your device...` 诱导语。
- 33 权限三组件 + Debug 调试签名，静态即可穿透加壳精准判黑。

## 4. 完整诱导与攻击链还原

以假 Chrome 更新诱导侧载 -> 借安全防护话术诱开无障碍服务 -> 静默夺取设备管理与通知监听并执行银行覆盖层与短信拦截。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Accessibility-Abuse`, `Android-DeviceAdmin-Persistence`, `Android-Notification-Listener`
- **诱导心理机制**：`fake-chrome-update-lure`, `protect-your-device-a11y-persuasion`
- **对抗逃逸特征**：`android-debug-key-signing`, `encrypted-stub-dex`, `single-char-and-random-arsc-keys`
- **分层落地判定**：`SG` 针对 `CN=Android Debug` 签名且冒充 `Chrome` 并申报 `a11y+admin+notif` 直接 100% 拦截；`HSDR` 与 `page-tagger` 在运行期双层兜底。
