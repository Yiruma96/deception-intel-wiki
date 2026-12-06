---
title: "[sample] Hook (com.xcytrjoux.cqhfynogu / 9ba6ece1) 2025-01 Chrome Update三联特权服务+单空格DeviceAdmin与加壳隐藏DEX逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Hook"
platform: "Android"
sha256: "9ba6ece1a921ccf5dd5a13e4fcbf4fa64601d3503a5995ea30f6826eff94afa1"
package: "com.xcytrjoux.cqhfynogu"
parent_event: "../[事件] Hook v3安卓木马假冒Google Pay与NFC及勒索覆盖层诱导输PIN卡密.md"
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9ba6ece1a921ccf5\9ba6ece1a921ccf5dd5a13e4fcbf4fa64601d3503a5995ea30f6826eff94afa1.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9ba6ece1a921ccf5dd5a13e4fcbf4fa64601d3503a5995ea30f6826eff94afa1.zip"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_device_admin", "android_notification_listener", "android_overlay", "android_banking_overlay"]
coercion_mechanisms: ["fake_chrome_update_impersonation", "single_space_device_admin_stealth"]
evasion_techniques: ["encrypted_packed_dex_zero_static_lures", "no_launcher_icon_manifest", "aosp_debug_cert_signing"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# [sample] Hook (`com.xcytrjoux.cqhfynogu` / `9ba6ece1`) 2025-01 `Chrome Update` 三联特权服务 + 单空格 `DeviceAdmin` 与加壳隐藏 DEX 逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Hook (2025-01-17)** → [Hook v3 安卓银行与覆盖层木马案](../[事件]%20Hook%20v3安卓木马假冒Google%20Pay与NFC及勒索覆盖层诱导输PIN卡密.md) |
| 完整 SHA-256 | `9ba6ece1a921ccf5dd5a13e4fcbf4fa64601d3503a5995ea30f6826eff94afa1` |
| 包名 / SDK / 大小 | `com.xcytrjoux.cqhfynogu` / `minSdk=27 → targetSdk=28` / `5,052,990` 字节 |
| 伪装身份与三联服务 | 应用与无障碍名：**`Chrome Update`**（`com.mutuyapisomika.fapaxo.boredecifuxuda.zarito`）｜ 设备管理 `dane` 的 `label=" "`（**单空格隐身**）｜ 另挂通知监听服务 |
| 签名证书 | `CN=Android Debug, OU=Android, O=Unknown, C=US` |
| 权限与静态可见性 | 33 项全量隐私权限（短信/通话记录/录音/相机/悬浮窗/卸载包/电池白名单）；静态 DEX 行为命中 0、字符串命中 0 — **全量加密加壳隐藏二阶段载荷** |
| 本地落盘样本路径 | [9ba6ece1...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9ba6ece1a921ccf5/9ba6ece1a921ccf5dd5a13e4fcbf4fa64601d3503a5995ea30f6826eff94afa1.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9ba6ece1a921ccf5\9ba6ece1a921ccf5dd5a13e4fcbf4fa64601d3503a5995ea30f6826eff94afa1.apk`) |
| 本地加密归档包 | [9ba6ece1...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/9ba6ece1a921ccf5dd5a13e4fcbf4fa64601d3503a5995ea30f6826eff94afa1.zip)（密码 `infected`） |

## 2. 2025 全密文加壳变体的静态抗分析特征与 Manifest 必然暴露点

1. **DEX 全密文屏蔽静态字符串与 API 扫描**：与未加壳的 `Hook 341c5b8d` 相比，本 2025-01 样本外层 DEX 经过高强度加壳，令直接基于 DEX 字符串/API 的静态扫描结果全部归零（`behav=0, lure=0`），且包名随机音节化。
2. **Android 系统契约倒逼 Manifest 必然暴露三联恶意骨架**：由于 Android 系统要求无障碍服务、设备管理器与通知监听必须在安装期于 `AndroidManifest.xml` 静态声明，本样本不可避免地暴露了“AOSP Debug 签名 + 冒充 `Chrome Update` + 三联特权服务 + 单空格 `label=" "` 设备管理器 + 33 项全量通信监听权限”。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + 3B-Agent（可 100% 穿透加壳 ✅）**：即使外层 DEX 零可读代码，**SG** 仅凭 Manifest 契约异常组合即可高置信标黑；一旦运行期解壳后弹出 Chrome 更新诱导页并跳设置，**HSDR + page-tagger** 立即可在渲染层二次锁死。
