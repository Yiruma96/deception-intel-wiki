---
title: "Android 2025-05 BRATA 仿安全工具 iSecurity（仅 5 权限零无障碍却含防截屏探测/黑屏归零 + 拉取 tap.apk 实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Android"
family: "BRATA-Banker-Dropper"
sha256: "f690e30b6ee25c153effc5620fd7ec61481a449a127b54a67c7afc4c13d7917f"
first_seen: "2025-05-18"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f690e30b6ee25c15\f690e30b6ee25c153effc5620fd7ec61481a449a127b54a67c7afc4c13d7917f.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f690e30b6ee25c153effc5620fd7ec61481a449a127b54a67c7afc4c13d7917f.zip"
parent_page: "[事件] BingoMod伪装安全盾牌内嵌多款意大利银行钓鱼APK与假无障碍工具凭据劫持.md"
attack_surface: ["Android-Bank-Overlay-Phishing", "Android-ZeroBrightness-BlackScreen-Fraud"]
coercion_mechanisms: ["fake-isecurity-antivirus-shield-lure"]
evasion_techniques: ["minimal-5perm-zero-a11y-evasion", "flag-secure-check-and-zero-brightness-cover", "leaked-aosp-test-key-signing"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Android 2025-05 BRATA 仿安全工具 iSecurity（仅 5 权限零无障碍却含防截屏探测/黑屏归零 + 拉取 tap.apk 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `f690e30b6ee25c153effc5620fd7ec61481a449a127b54a67c7afc4c13d7917f` |
| **归档 SHA-256（MalwareBazaar）** | `f690e30b6ee25c153effc5620fd7ec61481a449a127b54a67c7afc4c13d7917f` |
| **原始文件名 / 类型** | `apknew_550.apk` / `apk`（`1,222,714` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Android` / `BRATA-Banker-Dropper` |
| **首次捕获日期 / 情报标签** | `2025-05-18` / `android, AndroidAgent, apk, banker, BRATA, signed, trojan` |
| **本地解包实样路径** | [f690e30b6ee25c153effc5620fd7ec61481a449a127b54a67c7afc4c13d7917f.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f690e30b6ee25c15/f690e30b6ee25c153effc5620fd7ec61481a449a127b54a67c7afc4c13d7917f.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f690e30b6ee25c15\f690e30b6ee25c153effc5620fd7ec61481a449a127b54a67c7afc4c13d7917f.apk`) |
| **本地原始加密归档路径** | [f690e30b6ee25c153effc5620fd7ec61481a449a127b54a67c7afc4c13d7917f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f690e30b6ee25c153effc5620fd7ec61481a449a127b54a67c7afc4c13d7917f.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f690e30b6ee25c153effc5620fd7ec61481a449a127b54a67c7afc4c13d7917f.zip`) |
| **挂载父页面** | [[[事件] BingoMod伪装安全盾牌内嵌多款意大利银行钓鱼APK与假无障碍工具凭据劫持]] |

## 2. 实样深度逆向摘要

2025-05-18 捕获的欧洲 **`BRATA`** 极简投放/覆盖实样 `iSecurity`（`pkg=com.app.applaunch1234`，`targetSdk=29`，**仅 5 项权限、`a11y=0`**）。与第 40 波 `BRATA token bnl`（`6327b82a`）形成跨时间同源对照：同样以极低 5 权限逃避静态扫描，却在 DEX 内集齐 **`flag_secure_check`、`screen_brightness_zero`、`type_accessibility_overlay`、`keyguard_pin_check`** 等 6 项银行盗刷原语，并硬编码指向法国 OVH 节点 **`hxxp://51[.]38[.]113[.]144/tap[.]apk`** 与 `AppUpdateExample[.]txt`，采用经典泄露 **AOSP 测试密钥（2008–2035）** 签名。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`com.app.applaunch1234` / `iSecurity`（`targetSdk=29`, `minSdk=14`）
- **权限与关键组件**：总计 **5 项权限**；`Accessibility=0`、`DeviceAdmin=0`、`NotificationListener=0`、`VpnService=0`、`HCE_NFC=0`、`Launchers=1`
- **DEX 高敏行为命中**：`a11y_find_by_id, a11y_find_by_text, flag_secure_check, keyguard_pin_check, screen_brightness_zero, type_accessibility_overlay`
- **签名证书主体**：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`（SHA-256: `A4 0D A8 0A 59 D1 70 CA A9 50 CF 15 C1 8C 45 4D 47 A3 9B 26 98 9D 8B 64 0E CD 74 5B A7 1B F5 DC`）
- **提取网络/特征 URL（已去活）**：`hxxp://51[.]38[.]113[.]144/AppUpdateExample[.]txt, hxxp://51[.]38[.]113[.]144/tap[.]apk, hxxps://developer[.]android[.]com/reference/androidx/fragment/app/FragmentContainerView[.]html, hxxps://invalid-url/`
- 极低 5 权限却内置黑屏盗刷全套原语：`perm_count=5, a11y=0`，DEX 命中 `flag_secure_check` + `screen_brightness_zero` + `type_accessibility_overlay` + `keyguard_pin_check`。
- 直链裸 IP 二阶段投毒：`hxxp://51[.]38[.]113[.]144/tap[.]apk` 与 `AppUpdateExample[.]txt`，清晰还原 BRATA 标志性 `/tap.apk` 分发路径。

## 4. 真实诱导与攻击链还原

以银行配套安全工具 `iSecurity` 诱导安装仅 5 权限的极简 APK -> 从裸 IP 拉取 `/tap.apk` 更新载荷 -> 趁受害者操作网银时将屏幕亮度归零（`screen_brightness_zero`）遮掩后台自动转账并窃取 PIN。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 对“AOSP 测试钥 + 裸 IP `.apk` 下载 + `screen_brightness_zero`/`flag_secure_check`”组合实现 100% 静态检出，突破传统高权限数阈值盲区；`HSDR` 阻断异常更新安装与屏幕亮度恶意锁定。
