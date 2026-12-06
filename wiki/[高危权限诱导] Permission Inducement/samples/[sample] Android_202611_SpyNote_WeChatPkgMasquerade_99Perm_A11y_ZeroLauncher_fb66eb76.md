---
title: "Android 2026-11 SpyNote 冒充微信包名 com.tencent.mm（99 项极限权限 + 无障碍 + 零桌面图标 + 印度斋浦尔自签实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Android"
family: "SpyNote-WeChatMasq"
sha256: "fb66eb769214cbfa179ad5ef967666df63c78c69464d99a125d911e11d13cfe3"
first_seen: "2026-11-19"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fb66eb769214cbfa\fb66eb769214cbfa179ad5ef967666df63c78c69464d99a125d911e11d13cfe3.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\fb66eb769214cbfa179ad5ef967666df63c78c69464d99a125d911e11d13cfe3.zip"
parent_page: "[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马.md"
attack_surface: ["Android-Accessibility-Abuse", "Android-Brand-PackageName-Spoofing", "Android-HyperPermission-SpyRAT"]
coercion_mechanisms: ["fake-wechat-package-masquerade", "hidden-zero-launcher-persistence"]
evasion_techniques: ["official-wechat-packagename-collision", "zero-launcher-activity-hiding", "blank-app-label-stealth", "jaipur-india-self-signed-cert"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Android 2026-11 SpyNote 冒充微信包名 com.tencent.mm（99 项极限权限 + 无障碍 + 零桌面图标 + 印度斋浦尔自签实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `fb66eb769214cbfa179ad5ef967666df63c78c69464d99a125d911e11d13cfe3` |
| **归档 SHA-256（MalwareBazaar）** | `fb66eb769214cbfa179ad5ef967666df63c78c69464d99a125d911e11d13cfe3` |
| **原始文件名 / 类型** | `1fbbfe2445e449138d3ed1d300917b30.apk` / `apk`（`3,104,602` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Android` / `SpyNote-WeChatMasq` |
| **首次捕获日期 / 情报标签** | `2026-11-19` / `apk, signed, Spynote` |
| **本地解包实样路径** | [fb66eb769214cbfa179ad5ef967666df63c78c69464d99a125d911e11d13cfe3.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/fb66eb769214cbfa/fb66eb769214cbfa179ad5ef967666df63c78c69464d99a125d911e11d13cfe3.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fb66eb769214cbfa\fb66eb769214cbfa179ad5ef967666df63c78c69464d99a125d911e11d13cfe3.apk`) |
| **本地原始加密归档路径** | [fb66eb769214cbfa179ad5ef967666df63c78c69464d99a125d911e11d13cfe3.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/fb66eb769214cbfa179ad5ef967666df63c78c69464d99a125d911e11d13cfe3.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\fb66eb769214cbfa179ad5ef967666df63c78c69464d99a125d911e11d13cfe3.zip`) |
| **挂载父页面** | [[[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马]] |

## 2. 实样深度逆向摘要

2026-11-19 实时捕获的极端高权 `SpyNote` 实样（`fb66eb76`）。该样本直接**冒用国民级通信软件微信的官方包名 `com.tencent.mm`**，却将应用显示名留空（`app_name=`）、隐藏全部桌面入口（`launchers=0`），一次性申请高达 **99 项系统与隐私权限** 并注册 `AccessibilityService`，签名证书则为明显的印度斋浦尔自签串 **`CN=ASTRA, OU=Hello oe, O=Boos, L=Jaipur, ST=Rajeshthan, C=IN`**，与正版腾讯证书形成 100% 静态矛盾。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`com.tencent.mm` / `(空显示名)`（`targetSdk=28`, `minSdk=16`）
- **权限与关键组件**：总计 **99 项权限**；`Accessibility=1`、`DeviceAdmin=0`、`NotificationListener=0`、`VpnService=0`、`HCE_NFC=0`、`Launchers=0`
- **签名证书主体**：`Common Name: ASTRA, Organizational Unit: Hello oe, Organization: Boos, Locality: Jaipur, State/Province: Rajeshthan, Country: IN`（SHA-256: `A6 46 C3 19 46 9A DD 12 71 41 C0 4F 86 9B A7 EB 2A A2 85 F7 59 C2 44 32 20 4C 3A CD 76 82 3F 38`）
- 国民应用包名碰撞 + 99 权限极限索权：`pkg = com.tencent.mm`、`perm_count = 99`、`a11y = 1`、`launchers = 0`、`targetSdk = 28`。
- 证书-包名严重背离：`CN=ASTRA, O=Boos, L=Jaipur, C=IN` 绝不可能是腾讯微信官方发行签名。

## 4. 真实诱导与攻击链还原

针对未装官方微信或通过第三方分发渠道诱骗侧载假微信更新包 -> 零图标隐藏且名留空 -> 诱导授予无障碍后借 99 项权限全面监控聊天、录屏、通话与短信 OTP。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对高价值国民包名（`com.tencent.mm`）与证书白名单不匹配直接 100% 秒级判黑；`HSDR` 与 `page-tagger` 拦截其无障碍授权流程。
